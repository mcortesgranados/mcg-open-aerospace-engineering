# Project 05 — NASA Repository Registry

> Status: working prototype · Class: `ORIGINAL` · Phase 2 · Verified: 2026-11-29
>
> **Independent educational project. Not an official NASA system.** The data is public GitHub metadata;
> the opinion about which repositories matter is this repository's own.

A read-only web application over the MS Access registry: Spring Boot serves the `nasa_github_repositories`
table as JSON, React renders it with search, filters, sorting and pagination.

---

## 1. Purpose

Make the 636-repository snapshot usable without opening Access: find a repository by name, filter by
language, license or age, sort by last push, and see at a glance how much of the organisation has no
declared license.

It is also the smallest honest example of the repository's own architecture: a typed API over a real
database, a typed client, no mock data.

## 2. Architecture

```mermaid
flowchart LR
  ACC[(MS Access<br/>nasa_github_repositories.accdb)] -->|UCanAccess JDBC| API[Spring Boot 3.5<br/>JdbcTemplate]
  API -->|/api/repositories<br/>/api/filters<br/>/api/stats| UI[React 19 + TypeScript<br/>Vite]
```

| Decision | Reason |
| --- | --- |
| **UCanAccess** as the JDBC driver | Pure Java, no ODBC bridge and no Office required on the server; reads `.accdb` directly through Jackcess |
| **JdbcTemplate**, not JPA | Hibernate has no maintained Access dialect; the API is five SELECTs, so an ORM adds risk without benefit |
| **Explicit `DataSource` bean** | A stray `SPRING_DATASOURCE_URL` in the environment overrides `application.properties` and silently points the app at another database — see §7 |
| **Filtering in SQL, paging in Java** | Access SQL has no `LIMIT/OFFSET`; the filtered set is small enough to slice in memory, which keeps the query readable |
| **snake_case JSON** | The wire format matches the column names and the CSV, so there is one vocabulary across database, API and UI |

## 3. API

| Endpoint | Parameters | Returns |
| --- | --- | --- |
| `GET /` | — | HTML landing page: what the service is, the three endpoints, and why `/api/...` is the real surface |
| `GET /api/repositories` | `q`, `language`, `license`, `age_unit`, `contribution_status`, `recent_days`, `sort` (`pushed`\|`name`\|`language`\|`license`\|`owner`), `dir` (`asc`\|`desc`), `page`, `size` (≤200) | `{ items[], page, size, total, total_pages }` |
| `GET /api/filters` | — | distinct `languages`, `licenses`, `age_units` |
| `GET /api/stats` | — | totals, missing-language / missing-license counts, top-10 groupings |
| `GET /api/analytics` | — | consolidated aggregates for the Statistics tab: totals with coverage percentages, all languages/licenses/age units, age buckets, 24-month push history, 12 most/least recent, mean age by language, license split per bucket |

```bash
curl "http://localhost:8080/api/repositories?language=Python&sort=name&dir=asc&size=3"
curl "http://localhost:8080/api/stats"
```

Sort keys are whitelisted (unknown values fall back to `pushed`), so the sort column cannot carry SQL.

## 4. Layout

```text
05-nasa-repository-registry/
├── backend/                          # Spring Boot 3.5, Java 21
│   ├── pom.xml
│   ├── Probe.java                    # standalone connectivity probe (see §6)
│   └── src/main/java/org/openaerospace/registry/
│       ├── RegistryApplication.java
│       ├── config/DataSourceConfig.java
│       ├── config/CorsConfig.java
│       ├── domain/{RepositoryRecord,PageResponse}.java
│       ├── repository/RegistryRepository.java
│       ├── service/RegistryService.java
│       ├── service/AnalyticsService.java
│       └── web/{RegistryController,LandingController}.java
└── frontend/                         # React 19 + TypeScript + Vite
    ├── vite.config.ts                # /api proxied to :8080
    └── src/
        ├── App.tsx                 # tab shell (Registry | Statistics)
        ├── pages/{RegistryPage,StatsPage}.tsx
        ├── components/Chart.tsx    # ECharts wrapper (init/resize/dispose)
        └── {api.ts,types.ts,styles.css}
```

## 4b. Statistics tab (27 charts, 5 consolidated tables)

`/api/analytics` returns one consolidated payload; the tab renders it without further client-side joins.

| # | Chart | Type | Source field |
| --- | --- | --- | --- |
| 1 | Language distribution (top 15 of 46) | vertical bar | `by_language` |
| 2 | License distribution (9 labels) | doughnut | `by_license` |
| 3 | License coverage | doughnut | `totals.with_license` |
| 4 | Language coverage | doughnut | `totals.with_language` |
| 5 | Age buckets (6 bins) | bar with labels | `age_buckets` |
| 6 | Pushes per month, 24 months | area line | `pushes_by_month` |
| 7 | Most recently pushed (12) | horizontal bar | `recent` |
| 8 | Least recently pushed (12) | horizontal bar | `oldest` |
| 9 | Mean age by language (≥5 repos) | horizontal bar | `mean_age_days_by_language` |
| 10 | License status per age bucket | stacked bar | `license_by_age_bucket` |
| 11 | Language treemap | treemap | `by_language` |
| 12 | License coverage gauge | gauge | `totals.license_coverage_pct` |
| 13 | Elapsed time bins + cumulative share | bar + line combo | `elapsed_bins` |
| 14 | Pushes by year, all time | bar | `by_year` |
| 15 | Month × year heatmap | heatmap | `heatmap` |
| 16 | Cumulative age distribution | step line | `age_curve` |
| 17 | Elapsed bins × top 6 languages | stacked bar | `language_by_bucket` |
| 18 | License mix among licensed only | doughnut | `by_license` (filtered) |
| 19 | Volume vs mean age | scatter | `language_stats` |
| 20 | License coverage per language | 100 % stacked bar | `language_stats` |
| 21 | Reported age unit, verbatim | bar | `by_age_unit` |
| 22 | Description length | bar | `desc_length` |
| 23 | Language coverage gauge | gauge | `totals.language_coverage_pct` |
| 24 | Coverage funnel | funnel | `coverage_funnel` |
| 25 | Contribution status, **log axis** | horizontal bar | `by_contribution_status` |
| 26 | Contribution status by elapsed bin | stacked bar | `contribution_by_bucket` |
| 27 | Contribution status by language | stacked bar, scrollable legend | `contribution_by_language` |

Plus five consolidated tables, each pairing with a chart:

| Table | Contents | Pairs with | Check |
| --- | --- | --- | --- |
| **1 — elapsed time** | Bins from `< 1 hour` to `> 3 years` with count, share, cumulative share, licensed count and % licensed; the median bin is highlighted | chart 13 | counts sum to 636 |
| **2 — license** | Every label with count, share and a distribution bar | chart 2 | counts sum to 636 |
| **3 — age bucket × license** | Licensed / unlicensed / total / % licensed per bucket | chart 10 | totals sum to 636 |
| **4 — contribution × elapsed time** | Status rows against the ten elapsed bins, with row and column totals | chart 26 | every row and the grand total equal 636 |
| **5 — contribution × language** | Status rows against the top eight languages plus Not specified and Other | chart 27 | rows and the grand total equal 636 |

Table 1 is the operational answer to "how many repositories were modified N ago": 41.7 % were last touched more than three years ago, the median repository sits in the 1–3 year bin, and license coverage in the oldest bins is roughly half that of the newest.

ECharts is loaded lazily: the Registry tab ships 223 KB, the Statistics tab pulls a 1.1 MB chunk only when opened.
## 4c. Table presentation

The Language, License, Updated and Public columns are centre-aligned (Repository stays left, because names are
left-anchored text). Language and license values render as coloured chips:

| Concern | Decision |
| --- | --- |
| Brand colours | Twelve languages keep a fixed hue (Python blue, C++ pink-red, JavaScript amber, Shell green…), as do Apache-2.0 (green), MIT (amber) and BSD (cyan) |
| Everything else | Assigned from a sorted registry of the languages the API reports: `slot = index % FREE_SLOTS`, `tone = index / FREE_SLOTS`. Injectivity is structural, not probabilistic |
| Why not a hash | Hashing produced ten identical chips across 44 languages (birthday problem); `OCaml` and `TypeScript` were the same periwinkle |
| Tones | Three lightness steps per hue: text on 92 % / 96 % / 87 % backgrounds, giving a worst-case contrast of 5.46:1 |
| Unknown metadata | `Not specified` uses one neutral amber chip, never a category colour — absence is not a category |

Measured after the change: 44 languages → 44 distinct chips, 0 collisions; centring off by 0.0 px across all 25
rows; lowest contrast 5.46:1 (AA needs 4.5).
## 4d. Contribution status

A sixth column, `contribution_status`, answers a different question from the rest of the row: not *what* the
repository is, but *whether an outsider can act on it*. It is derived by `tools/scan_contributions.py` from
four probes per repository — `CONTRIBUTING.md` (or imperative guidance in the `README`), `CODE_OF_CONDUCT.md`, `GOVERNANCE.md` (read from
`raw.githubusercontent.com`, so no API quota is consumed) plus the GitHub `has_issues` flag.

| Status | Contract | Chip |
| --- | --- | --- |
| `open` | guide + code of conduct + issues | green |
| `documented` | guide + issues | blue |
| `silent` | issues only, no rules | grey |
| `gated` | guide but issues disabled | amber |
| `closed` | neither | red |

Distribution over 636 repositories: **open 14 · documented 135 · silent 471 · gated 3 · closed 13**. Guide located in `CONTRIBUTING.md` 110, in `README.md` 42, nowhere 484.
The same definitions are published in the app, below the table, as six cards with live counts — so the meaning of a
chip never depends on reading the source of the scanner.
`nasa/fprime` scores 4/4; `nasa/opera-sds-pcm` is `closed`. Shortlist and reasoning:
[`docs/contributions.md`](../../docs/contributions.md).

## 4e. Recent tab — four months

A third tab lists every repository pushed within **122 days** of the snapshot (four months at 30.44 days
each): **209 of 636**, newest first, 50 per page.

| Metric | Value |
| --- | --- |
| In the window | 209 (32.9 % of the capture) |
| Pushed in the last 30 days | 125 |
| Open to contributions in the same window | 10 |

The window is measured against `captured_on`, not against today. The registry is a fixed capture of
`last_pushed`, so a rolling window would quietly empty itself as real time passed with no new data; the tab
states the snapshot date next to the window instead.

The KPI strip mixes two scopes on purpose and says so: 209 / 33 % / 122 days describe the window, while the
"open to contributions" figure is fetched separately with the same `recent_days` filter — an earlier version
counted only the visible page and changed value as you paged.

## 5. Run

```bash
# 1. build the database (see 08-DATASETS-AND-APIS/datasets/nasa-repositories.md)
python tools/export_nasa_repos.py --org nasa --out db/nasa_github_repositories.csv
pwsh -NoProfile -File tools/build_access_db.ps1

# 2. backend  ->  http://localhost:8080
cd 09-ENGINEERING-PROJECTS/05-nasa-repository-registry/backend
mvn -q -DskipTests package && java -jar target/nasa-repository-registry-0.1.0.jar

# 3. frontend ->  http://localhost:5173
cd ../frontend && npm install && npm run dev
```

`REGISTRY_DB` overrides the database path. The frontend needs no configuration: Vite proxies `/api`.

## 6. Verification performed (2026-11-29)

| Check | Result |
| --- | --- |
| `Probe.java` standalone JDBC | `PROBE OK` — 636 rows, `VARCHAR`/`INTEGER`/`BOOLEAN` types, lower-case columns |
| `/api/stats` | total 636, public 636, missing license 261, missing language 108 |
| `/api/repositories?size=3` | 636 rows, 212 pages, correct slice |
| `?language=Python` | 170 rows |
| `?q=flight` | 44 rows |
| `?sort=name&dir=asc` | alphabetical, first row `889-Compliance-SAM-Tool-` |
| Browser (React) | 25 rows/page, 26 pages; search "flight" → 44; Python → 170; sort toggles ▲/▼; Next advances to page 2 |
| Console | no JS errors, every `/api/*` call 200 |
| Layout | 1280 px: `scrollWidth == innerWidth`, zero clipped cells |
| `GET /` | 200, styled landing page; `/api/nope` still 404 (JSON for clients, whitelabel for browsers) |
| `/api/analytics` | 636 rows; 375 licensed (59.0%), 528 with language (83.0%), mean age 1095.5 days |
| Statistics tab | 24 cards, 26 canvas elements (the heatmap draws 3 zrender layers), 0 blank, no ECharts warnings |
| Tables 1, 2 and 3 | elapsed bins, license counts and bucket counts all sum to 636; median bin 1-3 years at 58.3 % cumulative |
| Resize 1280 → 700 px | grid collapses to one column; canvas backing store follows CSS width (658 px), no overflow, 0 clipped nodes |
| Tab switch | returning to Registry unmounts the charts (0 canvases), table and filters still work |
| Contribution column | six columns fit at 1280 px with no clipping; fprime `open`, harmony-casper `documented`, AI4LS `silent` |
| Filter `open` | 12 rows on a single page; chips open `#e8f5e9`, silent `#eceff1`, closed `#ffebee` (contrast 7.00 / 6.27 / 5.75) |
| Regression found | a field missing from `/api/filters` blanked the whole page; the API now returns it and the client guards the property |

`Probe.java` exists because the JDBC step is the one that cannot be reasoned about: it isolates whether
UCanAccess can open the file and what the column names look like, before any Spring code runs.

## 7. Known issues and traps

| Issue | Detail |
| --- | --- |
| **Ambient `SPRING_DATASOURCE_URL`** | On the development machine an environment variable pointed at an unrelated MySQL database. Spring's relaxed binding outranks `application.properties`, so the app started with the wrong URL and failed with *"Driver … claims to not accept jdbcUrl"*. Fixed by reading `registry.db.path` in an explicit bean |
| Connection cost | UCanAccess mirrors the file into an in-memory HSQLDB per connection (~1–2 s), so the pool is capped at 2 |
| No `LIMIT/OFFSET` | Paging happens in the service; at 636 rows that is instant, but it would not scale to millions |
| Read-only by convention | Only `SELECT`s are issued; the driver opens the file read-write, so the `.accdb` must not be held open by Access while the service runs |
| Snapshot semantics | `age_value`/`age_unit` freeze at capture; `last_pushed` does not |
| StrictMode double fetch | In dev the first requests are aborted and repeated; expected React behaviour, absent in production builds |

## 8. Next steps

1. Add the `Reviewed` / `Notes` columns to the table and expose a PATCH endpoint, so the registry doubles as
   the review log for the source dossiers.
2. Replace in-memory paging with a keyset strategy once the table grows, or move the data to PostgreSQL.
3. Serve the built frontend from Spring Boot (`src/main/resources/static`) to collapse the stack to one port.
4. Cache `/api/stats` — it changes only when the snapshot is rebuilt.

## 9. Documentation requirements

- Keep this README and the dataset record in sync when the schema changes.
- Any new field must appear in: the Access generator, the CSV export, `RepositoryRecord`, the UI types and
  the dataset record. Five places, one change.
