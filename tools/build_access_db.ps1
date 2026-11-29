<#
.SYNOPSIS
    Build the MS Access repository registry from the exported CSV.

.DESCRIPTION
    Creates a new .accdb (Access 2007+ format) containing one table,
    Repositories, whose schema mirrors the GitHub repositories listing:

        RepoID        AutoNumber primary key
        FullName      owner/repo, unique
        RepoName      repository name
        Owner         organisation or user that owns it
        Language      primary language reported by GitHub
        License       license name, or "Not specified"
        AgeValue      integer magnitude of "last updated"
        AgeUnit       minutes | hours | days | weeks | months | years
        IsPublic      Yes/No
        URL           canonical repository URL
        Description   repository description (Long Text)
        LastPushed    absolute timestamp the age was measured from
        CapturedOn    when the snapshot was taken

    The age is deliberately split into two columns: a text-only column
    such as "2 hours ago" cannot be sorted or filtered numerically, and a
    numeric-only column cannot tell hours from days.

.PARAMETER Csv
    CSV produced by tools/export_nasa_repos.py

.PARAMETER Accdb
    Destination .accdb file. Overwritten if it exists.

.EXAMPLE
    pwsh -NoProfile -File tools/build_access_db.ps1 -Csv db/nasa-repos.csv -Accdb db/nasa-repositories.accdb

.NOTES
    Requires Microsoft Access. Two DAO limitations drove the structure of
    this script, both established by experiment on Office 16.0.20625:

    1. Creating the database through an out-of-process DAO engine
       (DAO.DBEngine.120.CreateDatabase) fails with "Could not find
       installable ISAM" (3170). The database is therefore created with
       Application.NewCurrentDatabase, inside the Access process.
    2. A user-defined field property (Description) cannot be appended
       before the field joins its collection: it fails with "Invalid
       operation" (3219). Descriptions are applied after the table exists.
#>
[CmdletBinding()]
param(
    [string]$Csv = "db/nasa-repos.csv",
    [string]$Accdb = "db/nasa-repositories.accdb"
)

$ErrorActionPreference = "Stop"

# DAO constants, hard-coded so the typelib does not have to be loaded
$dbLong = 4; $dbText = 10; $dbMemo = 12; $dbBoolean = 1; $dbDate = 8
$dbAutoIncrField = 16
$acFormat2007 = 12          # AcNewDatabaseFormat: 12 = Access 2007+ .accdb

if (-not (Test-Path $Csv)) { throw "CSV not found: $Csv" }
$rows = @(Import-Csv -Path $Csv -Encoding UTF8)
if ($rows.Count -eq 0) { throw "CSV contains no rows: $Csv" }

$accdbFull = [System.IO.Path]::GetFullPath((Join-Path (Get-Location) $Accdb))
$dir = Split-Path $accdbFull -Parent
if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
if (Test-Path $accdbFull) { Remove-Item $accdbFull -Force }

$fieldDescriptions = [ordered]@{
    FullName    = "owner/repo - unique identifier of the repository"
    RepoName    = "Repository name as published by GitHub"
    Owner       = "Organisation or user that owns the repository"
    Language    = "Primary language reported by GitHub, or 'Not specified'"
    License     = "License name as reported by GitHub, or 'Not specified' when none is shown"
    AgeValue    = "Magnitude of the last update; always read together with AgeUnit"
    AgeUnit     = "minutes | hours | days | weeks | months | years"
    IsPublic    = "Yes when the repository is publicly readable"
    URL         = "Canonical repository URL"
    Description = "Repository description (may be empty)"
    LastPushed  = "Timestamp the age was measured from (UTC)"
    CapturedOn  = "When this snapshot was taken (UTC)"
}

$app = New-Object -ComObject Access.Application
$app.Visible = $false
$app.UserControl = $false

try {
    $app.NewCurrentDatabase($accdbFull, $acFormat2007)
    $db = $app.CurrentDb()

    # ---------- table ----------
    $td = $db.CreateTableDef("Repositories")

    $id = $td.CreateField("RepoID", $dbLong)
    $id.Attributes = $dbAutoIncrField
    $td.Fields.Append($id)

    function Add-Field($name, $type, $size, $required, $allowZero, $validation, $validationText) {
        $f = $td.CreateField($name, $type)
        if ($size) { $f.Size = $size }
        if ($required) { $f.Required = $true }
        # AllowZeroLength is only meaningful (and only settable) on Text/Memo:
        # assigning it to a Long or Boolean field raises "Invalid operation" (3219).
        if ($type -eq $dbText -or $type -eq $dbMemo) { $f.AllowZeroLength = [bool]$allowZero }
        if ($validation) { $f.ValidationRule = $validation }
        if ($validationText) { $f.ValidationText = $validationText }
        $td.Fields.Append($f)
    }

    Add-Field "FullName"    $dbText 200 $true  $false $null $null
    Add-Field "RepoName"    $dbText 100 $true  $false $null $null
    Add-Field "Owner"       $dbText 100 $true  $false $null $null
    Add-Field "Language"    $dbText  50 $true  $false $null $null
    Add-Field "License"     $dbText 120 $true  $false $null $null
    Add-Field "AgeValue"    $dbLong $null $true  $false ">0" "AgeValue must be a positive integer."
    Add-Field "AgeUnit"     $dbText  10 $true  $false `
        "In ('minutes','hours','days','weeks','months','years')" `
        "AgeUnit must be minutes, hours, days, weeks, months or years."
    Add-Field "IsPublic"    $dbBoolean $null $true  $false $null $null
    Add-Field "URL"         $dbText 255 $true  $false $null $null
    Add-Field "Description" $dbMemo $null $false $true  $null $null
    Add-Field "LastPushed"  $dbDate $null $false $false $null $null
    Add-Field "CapturedOn"  $dbDate $null $false $false $null $null

    $db.TableDefs.Append($td)
    $t = $db.TableDefs.Item("Repositories")

    # ---------- field descriptions (only possible after the table exists) ----------
    foreach ($name in $fieldDescriptions.Keys) {
        $fld = $t.Fields.Item($name)
        try {
            $prop = $fld.CreateProperty("Description", $dbText, $fieldDescriptions[$name])
            $fld.Properties.Append($prop)
        } catch {
            try { $fld.Properties.Item("Description").Value = $fieldDescriptions[$name] } catch { }
        }
    }

    # ---------- indexes ----------
    $pk = $t.CreateIndex("PrimaryKey")
    $pk.Primary = $true; $pk.Unique = $true
    $pk.Fields.Append($pk.CreateField("RepoID"))
    $t.Indexes.Append($pk)

    $uniq = $t.CreateIndex("idxFullName")
    $uniq.Unique = $true
    $uniq.Fields.Append($uniq.CreateField("FullName"))
    $t.Indexes.Append($uniq)

    foreach ($spec in @(@("idxLanguage", "Language"), @("idxAgeUnit", "AgeUnit"), @("idxOwner", "Owner"))) {
        $ix = $t.CreateIndex($spec[0])
        $ix.Unique = $false
        $ix.Fields.Append($ix.CreateField($spec[1]))
        $t.Indexes.Append($ix)
    }

    # ---------- rows ----------
    # Values are assigned as strings on purpose. PowerShell's COM adapter pins the
    # type of a property the first time it is used, so assigning a String and then an
    # Int32 or DateTime to Field.Value fails with "Unable to cast ... to System.String".
    # Access coerces the textual values to Long, Yes/No and Date/Time on Update(); this
    # was verified by reading the stored types back with Typename().
    $rs = $db.OpenRecordset("Repositories")
    $n = 0
    foreach ($r in $rows) {
        $rs.AddNew()
        $rs.Fields.Item("FullName").Value    = [string]$r.FullName
        $rs.Fields.Item("RepoName").Value    = [string]$r.RepoName
        $rs.Fields.Item("Owner").Value       = [string]$r.Owner
        $rs.Fields.Item("Language").Value    = [string]$r.Language
        $rs.Fields.Item("License").Value     = [string]$r.License
        $rs.Fields.Item("AgeValue").Value    = [string]$r.AgeValue
        $rs.Fields.Item("AgeUnit").Value     = [string]$r.AgeUnit
        $rs.Fields.Item("IsPublic").Value    = if ($r.IsPublic -eq "TRUE") { "True" } else { "False" }
        $rs.Fields.Item("URL").Value         = [string]$r.URL
        $rs.Fields.Item("Description").Value = [string]$r.Description
        if ($r.LastPushed) { $rs.Fields.Item("LastPushed").Value = [string]$r.LastPushed }
        if ($r.CapturedOn) { $rs.Fields.Item("CapturedOn").Value = [string]$r.CapturedOn }
        $rs.Update()
        $n++
    }
    $rs.Close()

    # ---------- verification ----------
    $total = $db.OpenRecordset("SELECT COUNT(*) AS c FROM Repositories").Fields.Item("c").Value
    $public = $db.OpenRecordset("SELECT COUNT(*) AS c FROM Repositories WHERE IsPublic=True").Fields.Item("c").Value
    $units = $db.OpenRecordset("SELECT AgeUnit, COUNT(*) AS c FROM Repositories GROUP BY AgeUnit ORDER BY 2 DESC")
    $unitText = @()
    while (-not $units.EOF) {
        $unitText += ("{0}={1}" -f $units.Fields.Item("AgeUnit").Value, $units.Fields.Item("c").Value)
        $units.MoveNext()
    }
    $units.Close()

    "rows inserted     : $n"
    "rows verified     : $total"
    "public / private  : $public / $($total - $public)"
    "age units         : " + ($unitText -join ", ")
    "indexes           : " + (($t.Indexes | ForEach-Object { $_.Name }) -join ", ")
    "fields            : " + (($t.Fields | ForEach-Object { $_.Name }) -join ", ")

    $app.CloseCurrentDatabase()
}
finally {
    $app.Quit()
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}

"file              : $accdbFull"
"size              : {0:N0} bytes" -f (Get-Item $accdbFull).Length
