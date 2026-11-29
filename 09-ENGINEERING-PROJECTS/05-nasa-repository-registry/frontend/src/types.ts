/** Shapes returned by the Spring Boot API (snake_case, mirroring the Access columns). */

export interface Repository {
  repo_id: number
  full_name: string
  repo_name: string
  owner: string
  language: string
  license: string
  age_value: number
  age_unit: AgeUnit
  is_public: boolean
  url: string
  description: string | null
  last_pushed: string | null
  captured_on: string | null
  has_contributing: boolean
  has_code_of_conduct: boolean
  has_governance: boolean
  guide_source: 'CONTRIBUTING.md' | 'README.md' | 'none' | ''
  issues_enabled: boolean
  contribution_score: number
  contribution_status: ContributionStatus
  contribution_checked: string | null
}

export type AgeUnit = 'minutes' | 'hours' | 'days' | 'weeks' | 'months' | 'years'

/** Whether an outsider can act on the repository, derived by tools/scan_contributions.py. */
export type ContributionStatus = '' | 'open' | 'documented' | 'silent' | 'gated' | 'closed' | 'unscanned'

export interface Page<T> {
  items: T[]
  page: number
  size: number
  total: number
  total_pages: number
}

export interface Counted {
  label: string
  count: number
}

export interface Stats {
  total: number
  public_count: number
  missing_language: number
  missing_license: number
  by_language: Counted[]
  by_license: Counted[]
  by_age_unit: Counted[]
  by_contribution_status: Counted[]
  contribution_open: number
  contribution_documented: number
}

export interface Filters {
  languages: string[]
  licenses: string[]
  age_units: AgeUnit[]
  contribution_statuses: ContributionStatus[]
}

export type SortKey = 'pushed' | 'name' | 'language' | 'license' | 'owner'

/* ---------- consolidated analytics ---------- */

export interface AnalyticsTotals {
  repositories: number
  with_license: number
  with_language: number
  public_count: number
  license_coverage_pct: number
  language_coverage_pct: number
  mean_age_days: number
}

export interface RepoAge {
  label: string
  days: number
  language: string
  license: string
}

export interface MeanAge {
  label: string
  mean_days: number
  count: number
}

export interface BucketSplit {
  label: string
  licensed: number
  unlicensed: number
}

export interface Analytics {
  reference_time: string
  totals: AnalyticsTotals
  by_language: Counted[]
  by_license: Counted[]
  by_age_unit: Counted[]
  age_buckets: Counted[]
  pushes_by_month: Counted[]
  recent: RepoAge[]
  oldest: RepoAge[]
  mean_age_days_by_language: MeanAge[]
  license_by_age_bucket: BucketSplit[]
}

/* ---------- extended aggregates (charts 13-24 and table 1) ---------- */

export interface ElapsedBin {
  label: string
  count: number
  pct: number
  cumulative_pct: number
  licensed: number
  median_marker: boolean
}

export interface Heatmap {
  years: string[]
  months: string[]
  data: [number, number, number][]
}

export interface AgeCurvePoint {
  days: number
  pct: number
}

export interface LanguageStat {
  label: string
  count: number
  mean_days: number
  licensed: number
  licensed_pct: number
}

export type LanguageBucketRow = { label: string } & Record<string, number | string>

export type StatusBucketRow = { label: string } & Record<string, number | string>

export interface ContributionByLanguage {
  languages: string[]
  rows: (Record<string, number | string> & { label: string; total: number })[]
}

export interface AnalyticsExtended extends Analytics {
  elapsed_bins: ElapsedBin[]
  by_year: Counted[]
  heatmap: Heatmap
  age_curve: AgeCurvePoint[]
  language_by_bucket: LanguageBucketRow[]
  language_stats: LanguageStat[]
  desc_length: Counted[]
  coverage_funnel: Counted[]
  by_contribution_status: Counted[]
  contribution_signals: Counted[]
  contribution_by_bucket: StatusBucketRow[]
  contribution_by_language: ContributionByLanguage
}