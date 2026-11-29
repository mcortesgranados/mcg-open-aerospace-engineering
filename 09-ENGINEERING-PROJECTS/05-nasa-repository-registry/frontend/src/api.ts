import type { AnalyticsExtended, Filters, Page, Repository, SortKey, Stats } from './types'

const BASE = '/api'

export interface Query {
  q: string
  language: string
  license: string
  ageUnit: string
  contributionStatus: string
  recentDays?: number
  sort: SortKey
  dir: 'asc' | 'desc'
  page: number
  size: number
}

async function getJson<T>(url: string, signal?: AbortSignal): Promise<T> {
  const res = await fetch(url, { signal })
  if (!res.ok) {
    const body = await res.text()
    throw new Error(`${res.status} ${res.statusText}${body ? ` — ${body.slice(0, 200)}` : ''}`)
  }
  return (await res.json()) as T
}

export function fetchRepositories(query: Query, signal?: AbortSignal): Promise<Page<Repository>> {
  const params = new URLSearchParams({
    sort: query.sort,
    dir: query.dir,
    page: String(query.page),
    size: String(query.size),
  })
  if (query.q.trim()) params.set('q', query.q.trim())
  if (query.language) params.set('language', query.language)
  if (query.license) params.set('license', query.license)
  if (query.ageUnit) params.set('age_unit', query.ageUnit)
  if (query.contributionStatus) params.set('contribution_status', query.contributionStatus)
  if (query.recentDays) params.set('recent_days', String(query.recentDays))
  return getJson<Page<Repository>>(`${BASE}/repositories?${params}`, signal)
}

export function fetchFilters(signal?: AbortSignal): Promise<Filters> {
  return getJson<Filters>(`${BASE}/filters`, signal)
}

export function fetchStats(signal?: AbortSignal): Promise<Stats> {
  return getJson<Stats>(`${BASE}/stats`, signal)
}

export function fetchAnalytics(signal?: AbortSignal): Promise<AnalyticsExtended> {
  return getJson<AnalyticsExtended>(`${BASE}/analytics`, signal)
}