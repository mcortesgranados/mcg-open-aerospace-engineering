import { useEffect, useMemo, useRef, useState } from 'react'
import { fetchFilters, fetchRepositories, fetchStats } from './api'
import type { AgeUnit, Filters, Page, Repository, SortKey, Stats } from './types'

const PAGE_SIZES = [10, 25, 50, 100]

export default function App() {
  const [stats, setStats] = useState<Stats | null>(null)
  const [filters, setFilters] = useState<Filters | null>(null)
  const [page, setPage] = useState<Page<Repository> | null>(null)

  const [q, setQ] = useState('')
  const [debouncedQ, setDebouncedQ] = useState('')
  const [language, setLanguage] = useState('')
  const [license, setLicense] = useState('')
  const [ageUnit, setAgeUnit] = useState('')
  const [sort, setSort] = useState<SortKey>('pushed')
  const [dir, setDir] = useState<'asc' | 'desc'>('desc')
  const [pageIndex, setPageIndex] = useState(0)
  const [size, setSize] = useState(25)

  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const abort = useRef<AbortController | null>(null)

  // debounce the free-text search so typing does not fire a request per keystroke
  useEffect(() => {
    const t = setTimeout(() => setDebouncedQ(q), 300)
    return () => clearTimeout(t)
  }, [q])

  // reset to first page whenever a filter changes
  useEffect(() => {
    setPageIndex(0)
  }, [debouncedQ, language, license, ageUnit, sort, dir, size])

  useEffect(() => {
    const controller = new AbortController()
    Promise.all([fetchFilters(controller.signal), fetchStats(controller.signal)])
      .then(([f, s]) => {
        setFilters(f)
        setStats(s)
      })
      .catch((e: unknown) => {
        if ((e as Error).name !== 'AbortError') setError(String((e as Error).message))
      })
    return () => controller.abort()
  }, [])

  useEffect(() => {
    abort.current?.abort()
    const controller = new AbortController()
    abort.current = controller
    setLoading(true)
    fetchRepositories(
      { q: debouncedQ, language, license, ageUnit, sort, dir, page: pageIndex, size },
      controller.signal,
    )
      .then((p) => {
        setPage(p)
        setError(null)
      })
      .catch((e: unknown) => {
        if ((e as Error).name !== 'AbortError') setError(String((e as Error).message))
      })
      .finally(() => setLoading(false))
    return () => controller.abort()
  }, [debouncedQ, language, license, ageUnit, sort, dir, pageIndex, size])

  const snapshot = useMemo(() => {
    const raw = page?.items.find((r) => r.captured_on)?.captured_on
    return raw ? raw.replace('T', ' ').slice(0, 16) : '—'
  }, [page])

  const toggleSort = (key: SortKey) => {
    if (sort === key) setDir(dir === 'asc' ? 'desc' : 'asc')
    else {
      setSort(key)
      setDir(key === 'name' ? 'asc' : 'desc')
    }
  }

  const arrow = (key: SortKey) => (sort === key ? (dir === 'asc' ? ' ▲' : ' ▼') : '')

  return (
    <div className="shell">
      <header className="hero">
        <div>
          <div className="eyebrow">Open Aerospace Engineering · Project 05</div>
          <h1>NASA repository registry</h1>
          <p className="lead">
            Read-only view of the <code>nasa</code> GitHub organisation, served by a Spring Boot API over the
            MS Access table <code>nasa_github_repositories</code>. Snapshot: <strong>{snapshot}</strong>.
          </p>
        </div>
      </header>

      {stats && (
        <section className="kpis">
          <div className="kpi"><b>{stats.total}</b><span>repositories</span></div>
          <div className="kpi"><b>{stats.public_count}</b><span>public</span></div>
          <div className="kpi"><b>{stats.by_language.length}</b><span>languages (top 10 shown)</span></div>
          <div className="kpi warn"><b>{stats.missing_license}</b><span>without a license label</span></div>
          <div className="kpi warn"><b>{stats.missing_language}</b><span>without a language</span></div>
        </section>
      )}

      <section className="controls">
        <input
          className="search"
          type="search"
          placeholder="Search name, repository or description…"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        <select value={language} onChange={(e) => setLanguage(e.target.value)}>
          <option value="">All languages</option>
          {filters?.languages.map((l) => <option key={l} value={l}>{l}</option>)}
        </select>
        <select value={license} onChange={(e) => setLicense(e.target.value)}>
          <option value="">All licenses</option>
          {filters?.licenses.map((l) => <option key={l} value={l}>{l}</option>)}
        </select>
        <select value={ageUnit} onChange={(e) => setAgeUnit(e.target.value)}>
          <option value="">Any age</option>
          {filters?.age_units.map((u: AgeUnit) => <option key={u} value={u}>{u}</option>)}
        </select>
        <select value={size} onChange={(e) => setSize(Number(e.target.value))}>
          {PAGE_SIZES.map((s) => <option key={s} value={s}>{s} per page</option>)}
        </select>
        {(q || language || license || ageUnit) && (
          <button className="link" onClick={() => { setQ(''); setLanguage(''); setLicense(''); setAgeUnit('') }}>
            Clear filters
          </button>
        )}
      </section>

      {error && <div className="error">Could not load data: {error}</div>}

      <section className="tableWrap">
        <table>
          <thead>
            <tr>
              <th className="sortable" onClick={() => toggleSort('name')}>Repository{arrow('name')}</th>
              <th className="sortable" onClick={() => toggleSort('language')}>Language{arrow('language')}</th>
              <th className="sortable" onClick={() => toggleSort('license')}>License{arrow('license')}</th>
              <th className="sortable nowrap" onClick={() => toggleSort('pushed')}>Updated{arrow('pushed')}</th>
              <th className="nowrap">Public</th>
            </tr>
          </thead>
          <tbody>
            {page?.items.map((r) => (
              <tr key={r.repo_id}>
                <td>
                  <a href={r.url} target="_blank" rel="noreferrer">{r.repo_name}</a>
                  {r.description && <div className="desc">{r.description}</div>}
                </td>
                <td><span className="chip">{r.language}</span></td>
                <td>
                  <span className={r.license === 'Not specified' ? 'chip warn' : 'chip'}>
                    {r.license === 'Apache License 2.0' ? 'Apache-2.0' : r.license === 'MIT License' ? 'MIT' : r.license}
                  </span>
                </td>
                <td className="nowrap age">{r.age_value} {r.age_unit}</td>
                <td className="nowrap">{r.is_public ? 'Yes' : 'No'}</td>
              </tr>
            ))}
            {page && page.items.length === 0 && (
              <tr><td colSpan={5} className="empty">No repositories match these filters.</td></tr>
            )}
          </tbody>
        </table>
      </section>

      <footer className="pager">
        <span>
          {loading ? 'Loading…' : page ? `${page.total.toLocaleString()} rows · page ${page.page + 1} of ${Math.max(page.total_pages, 1)}` : ''}
        </span>
        <span className="buttons">
          <button disabled={!page || page.page <= 0} onClick={() => setPageIndex((p) => Math.max(0, p - 1))}>Previous</button>
          <button disabled={!page || page.page + 1 >= page.total_pages} onClick={() => setPageIndex((p) => p + 1)}>Next</button>
        </span>
      </footer>

      <p className="note">
        Age columns are a snapshot of “last updated” at capture time; <code>last_pushed</code> holds the absolute
        timestamp. License labels come from GitHub and are not SPDX identifiers — open the repository before
        assuming terms.
      </p>
    </div>
  )
}
