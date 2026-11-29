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
