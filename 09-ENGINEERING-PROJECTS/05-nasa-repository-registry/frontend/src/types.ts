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
}

export type AgeUnit = 'minutes' | 'hours' | 'days' | 'weeks' | 'months' | 'years'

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
}

export interface Filters {
  languages: string[]
  licenses: string[]
  age_units: AgeUnit[]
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
