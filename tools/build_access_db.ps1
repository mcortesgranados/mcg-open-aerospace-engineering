<#
.SYNOPSIS
    Build the MS Access repository registry from the exported CSV.

.DESCRIPTION
    Creates a new .accdb (Access 2007+ format) with one table,
    nasa_github_repositories, whose columns mirror the GitHub repository
    listing:

        repo_id      AutoNumber primary key
        full_name    owner/repo, unique
        repo_name    repository name
        owner        organisation or user that owns it
        language     primary language reported by GitHub
        license      license label, or "Not specified"
        age_value    integer magnitude of "last updated"
        age_unit     minutes | hours | days | weeks | months | years
        is_public    Yes/No
        url          canonical repository URL
        description  repository description (Long Text)
        last_pushed  absolute timestamp the age was measured from
        captured_on  when the snapshot was taken

    All identifiers are lower case. Access is case-insensitive, but lower
    case avoids bracket-quoting when the same data is read from Java, where
    UCanAccess returns column names exactly as stored.

    The age is deliberately split into two columns: a text-only column such
    as "2 hours ago" cannot be sorted or filtered numerically, and a
    numeric-only column cannot tell hours from days.

.PARAMETER Csv
    CSV produced by tools/export_nasa_repos.py

.PARAMETER Accdb
    Destination .accdb file. Overwritten if it exists.

.PARAMETER Table
    Table name. Default nasa_github_repositories.

.EXAMPLE
    pwsh -NoProfile -File tools/build_access_db.ps1 -Csv db/nasa_github_repositories.csv

.NOTES
    Requires Microsoft Access. Three DAO/COM limitations shaped this script,
    all established by experiment on Office 16.0.20625:

    1. Creating the database through an out-of-process DAO engine
       (DAO.DBEngine.120.CreateDatabase) fails with "Could not find
       installable ISAM" (3170). The database is therefore created with
       Application.NewCurrentDatabase, inside the Access process.
    2. A user-defined field property (Description) cannot be appended before
       the field joins its collection: it fails with "Invalid operation"
       (3219). Descriptions are applied after the table exists.
    3. Setting AllowZeroLength on a Long, Boolean or Date field raises 3219
       as well. It is applied to Text and Memo fields only.
#>
[CmdletBinding()]
param(
    [string]$Csv = "db/nasa_github_repositories_enriched.csv",
    [string]$Accdb = "db/nasa_github_repositories.accdb",
    [string]$Table = "nasa_github_repositories"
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
    full_name   = "owner/repo - unique identifier of the repository"
    repo_name   = "Repository name as published by GitHub"
    owner       = "Organisation or user that owns the repository"
    language    = "Primary language reported by GitHub, or 'Not specified'"
    license     = "License label as reported by GitHub, or 'Not specified' when none is shown"
    age_value   = "Magnitude of the last update; always read together with age_unit"
    age_unit    = "minutes | hours | days | weeks | months | years"
    is_public   = "Yes when the repository is publicly readable"
    url         = "Canonical repository URL"
    description = "Repository description (may be empty)"
    last_pushed = "Timestamp the age was measured from (UTC)"
    captured_on = "When this snapshot was taken (UTC)"
    has_contributing   = "Yes when the repository publishes CONTRIBUTING.md"
    has_code_of_conduct = "Yes when the repository publishes CODE_OF_CONDUCT.md"
    has_governance     = "Yes when the repository publishes GOVERNANCE.md"
    guide_source       = "Where the contribution guide lives: CONTRIBUTING.md, README.md or none"
    issues_enabled     = "Yes when the GitHub issue tracker is open"
    contribution_score = "0-4: contributing + code of conduct + governance + open issues"
    contribution_status = "open | documented | silent | gated | closed | unscanned"
    contribution_checked = "Date the contribution contract was probed"
}

$app = New-Object -ComObject Access.Application
$app.Visible = $false
$app.UserControl = $false

try {
    $app.NewCurrentDatabase($accdbFull, $acFormat2007)
    $db = $app.CurrentDb()

    # ---------- table ----------
    $td = $db.CreateTableDef($Table)

    $id = $td.CreateField("repo_id", $dbLong)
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

    Add-Field "full_name"   $dbText 200 $true  $false $null $null
    Add-Field "repo_name"   $dbText 100 $true  $false $null $null
    Add-Field "owner"       $dbText 100 $true  $false $null $null
    Add-Field "language"    $dbText  50 $true  $false $null $null
    Add-Field "license"     $dbText 120 $true  $false $null $null
    Add-Field "age_value"   $dbLong $null $true  $false ">0" "age_value must be a positive integer."
    Add-Field "age_unit"    $dbText  10 $true  $false `
        "In ('minutes','hours','days','weeks','months','years')" `
        "age_unit must be minutes, hours, days, weeks, months or years."
    Add-Field "is_public"   $dbBoolean $null $true  $false $null $null
    Add-Field "url"         $dbText 255 $true  $false $null $null
    Add-Field "description" $dbMemo $null $false $true  $null $null
    Add-Field "last_pushed" $dbDate $null $false $false $null $null
    Add-Field "captured_on" $dbDate $null $false $false $null $null
    Add-Field "has_contributing"    $dbBoolean $null $false $false $null $null
    Add-Field "has_code_of_conduct" $dbBoolean $null $false $false $null $null
    Add-Field "has_governance"      $dbBoolean $null $false $false $null $null
    Add-Field "guide_source"        $dbText 20 $false $true `
        "In ('CONTRIBUTING.md','README.md','none')" `
        "guide_source must be CONTRIBUTING.md, README.md or none."
    Add-Field "issues_enabled"      $dbBoolean $null $false $false $null $null
    Add-Field "contribution_score"  $dbLong    $null $false $false ">=0 AND <=4" "contribution_score must be between 0 and 4."
    Add-Field "contribution_status" $dbText 20 $false $true `
        "In ('open','documented','silent','gated','closed','unscanned')" `
        "contribution_status must be open, documented, silent, gated, closed or unscanned."
    Add-Field "contribution_checked" $dbDate $null $false $false $null $null

    $db.TableDefs.Append($td)
    $t = $db.TableDefs.Item($Table)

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
    $pk = $t.CreateIndex("pk_nasa_github_repositories")
    $pk.Primary = $true; $pk.Unique = $true
    $pk.Fields.Append($pk.CreateField("repo_id"))
    $t.Indexes.Append($pk)

    $uniq = $t.CreateIndex("idx_full_name")
    $uniq.Unique = $true
    $uniq.Fields.Append($uniq.CreateField("full_name"))
    $t.Indexes.Append($uniq)

    foreach ($spec in @(@("idx_language", "language"), @("idx_age_unit", "age_unit"), @("idx_owner", "owner"), @("idx_contribution_status", "contribution_status"))) {
        $ix = $t.CreateIndex($spec[0])
        $ix.Unique = $false
        $ix.Fields.Append($ix.CreateField($spec[1]))
        $t.Indexes.Append($ix)
    }

    # ---------- rows ----------
    # Values are assigned as strings on purpose: PowerShell's COM adapter pins the
    # type of a property the first time it is used, so assigning String then Int32
    # or DateTime to Field.Value fails. Access coerces on Update(); verified by
    # reading the stored types back with Typename().
    $rs = $db.OpenRecordset($Table)
    $n = 0
    foreach ($r in $rows) {
        $rs.AddNew()
        $rs.Fields.Item("full_name").Value   = [string]$r.FullName
        $rs.Fields.Item("repo_name").Value   = [string]$r.RepoName
        $rs.Fields.Item("owner").Value       = [string]$r.Owner
        $rs.Fields.Item("language").Value    = [string]$r.Language
        $rs.Fields.Item("license").Value     = [string]$r.License
        $rs.Fields.Item("age_value").Value   = [string]$r.AgeValue
        $rs.Fields.Item("age_unit").Value    = [string]$r.AgeUnit
        $rs.Fields.Item("is_public").Value   = if ($r.IsPublic -eq "TRUE") { "True" } else { "False" }
        $rs.Fields.Item("url").Value         = [string]$r.URL
        $rs.Fields.Item("description").Value = [string]$r.Description
        if ($r.LastPushed) { $rs.Fields.Item("last_pushed").Value = [string]$r.LastPushed }
        if ($r.CapturedOn) { $rs.Fields.Item("captured_on").Value = [string]$r.CapturedOn }
        $rs.Fields.Item("has_contributing").Value    = if ($r.HasContributing -eq "TRUE") { "True" } else { "False" }
        $rs.Fields.Item("has_code_of_conduct").Value = if ($r.HasCodeOfConduct -eq "TRUE") { "True" } else { "False" }
        $rs.Fields.Item("has_governance").Value      = if ($r.HasGovernance -eq "TRUE") { "True" } else { "False" }
        $rs.Fields.Item("guide_source").Value        = [string]$r.GuideSource
        $rs.Fields.Item("issues_enabled").Value      = if ($r.IssuesEnabled -eq "TRUE") { "True" } else { "False" }
        if ($r.ContributionScore) { $rs.Fields.Item("contribution_score").Value = [string]$r.ContributionScore }
        if ($r.ContributionStatus) { $rs.Fields.Item("contribution_status").Value = [string]$r.ContributionStatus }
        if ($r.ContributionChecked) { $rs.Fields.Item("contribution_checked").Value = [string]$r.ContributionChecked }
        $rs.Update()
        $n++
    }
    $rs.Close()

    # ---------- verification ----------
    $total = $db.OpenRecordset("SELECT COUNT(*) AS c FROM $Table").Fields.Item("c").Value
    $units = $db.OpenRecordset("SELECT age_unit, COUNT(*) AS c FROM $Table GROUP BY age_unit ORDER BY 2 DESC")
    $unitText = @()
    while (-not $units.EOF) {
        $unitText += ("{0}={1}" -f $units.Fields.Item("age_unit").Value, $units.Fields.Item("c").Value)
        $units.MoveNext()
    }
    $units.Close()

    "table             : $Table"
    "rows inserted     : $n"
    "rows verified     : $total"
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
