import { useEffect, useMemo, useRef, useState } from 'react'
import { fetchFilters, fetchRepositories, fetchStats } from '../api'
import { languageChip, licenseChip, registerLanguages, shortLicense } from '../palette'
import type { AgeUnit, Filters, Page, Repository, SortKey, Stats } from '../types'

const PAGE_SIZES = [10, 25, 50, 100]

const STATUS_DEFS: { status: string; signals: string; meaning: string }[] = [
  {
    status: 'open',
    signals: 'guide + code of conduct + issues · score 3-4',
    meaning: 'A stated process, a conduct policy and a working channel. This is the only status where proposing work is worth the effort.',
  },
  {
    status: 'documented',
    signals: 'guide + issues · score 2-3',
    meaning: 'The project says how to contribute and will read issues, but publishes no conduct policy. Workable; expect the process to be informal.',
  },
  {
    status: 'silent',
    signals: 'issues only · score 1',
    meaning: 'A tracker exists and nothing else. You can report a defect, but nothing tells you whether a patch would be welcome.',
  },
  {
    status: 'gated',
    signals: 'guide, issues disabled · score 1-2',
    meaning: 'Documentation written for an internal team. The rules are visible, the door is not.',
  },
  {
    status: 'closed',
    signals: 'neither · score 0',
    meaning: 'Published for transparency or reproducibility, not for co-development. Read it, fork it, cite it — do not queue a pull request.',
  },
  {
    status: 'unscanned',
    signals: 'not probed yet',
    meaning: 'Outside the last scan window. Re-run the scanner to fill this in.',
  },
]


export default function RegistryPage() {
  const [stats, setStats] = useState<Stats | null>(null)
  const [filters, setFilters] = useState<Filters | null>(null)
  const [page, setPage] = useState<Page<Repository> | null>(null)

  const [q, setQ] = useState('')
  const [debouncedQ, setDebouncedQ] = useState('')
  const [language, setLanguage] = useState('')
  const [license, setLicense] = useState('')
  const [ageUnit, setAgeUnit] = useState('')
  const [contribution, setContribution] = useState('')
  const [sort, setSort] = useState<SortKey>('pushed')
  const [dir, setDir] = useState<'asc' | 'desc'>('desc')
  const [pageIndex, setPageIndex] = useState(0)
  const [size, setSize] = useState(25)

  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const abort = useRef<AbortController | null>(null)

  useEffect(() => {
    const t = setTimeout(() => setDebouncedQ(q), 300)
    return () => clearTimeout(t)
  }, [q])

  useEffect(() => {
    setPageIndex(0)
  }, [debouncedQ, language, license, ageUnit, contribution, sort, dir, size])

  useEffect(() => {
    const controller = new AbortController()
    Promise.all([fetchFilters(controller.signal), fetchStats(controller.signal)])
      .then(([f, s]) => {
        setFilters(f)
        setStats(s)
        registerLanguages(f.languages)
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
      { q: debouncedQ, language, license, ageUnit, contributionStatus: contribution, sort, dir, page: pageIndex, size },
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
  }, [debouncedQ, language, license, ageUnit, contribution, sort, dir, pageIndex, size])

  const snapshot = useMemo(() => {
    const raw = page?.items.find((r) => r.captured_on)?.captured_on
    return raw ? raw.replace('T', ' ').slice(0, 16) : '—'
  }, [page])

  // The API may lag the client by one field after a schema change; guarding the
  // property (not just the object) keeps the whole page from unmounting.
  const contribStatuses = useMemo(
    () => (filters?.contribution_statuses ?? []).filter((s) => s),
    [filters],
  )

  const toggleSort = (key: SortKey) => {
    if (sort === key) setDir(dir === 'asc' ? 'desc' : 'asc')
    else {
      setSort(key)
      setDir(key === 'name' ? 'asc' : 'desc')
    }
  }

  const arrow = (key: SortKey) => (sort === key ? (dir === 'asc' ? ' ▲' : ' ▼') : '')

  return (
    <>
      <p className="snapshot">
        Table <code>nasa_github_repositories</code> · snapshot <strong>{snapshot}</strong>
      </p>

      {stats && (
        <section className="kpis">
          <div className="kpi"><b>{stats.total}</b><span>repositories</span></div>
          <div className="kpi"><b>{stats.public_count}</b><span>public</span></div>
          <div className="kpi"><b>{stats.by_language.length}</b><span>languages (top 10 shown)</span></div>
          <div className="kpi warn"><b>{stats.missing_license}</b><span>without a license label</span></div>
          <div className="kpi warn"><b>{stats.missing_language}</b><span>without a language</span></div>
          <div className="kpi good"><b>{stats.contribution_open}</b><span>open to outside contributions</span></div>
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
        <select value={contribution} onChange={(e) => setContribution(e.target.value)}>
          <option value="">Any contribution status</option>
          {contribStatuses.map((s) => <option key={s} value={s}>{s}</option>)}
        </select>
        <select value={size} onChange={(e) => setSize(Number(e.target.value))}>
          {PAGE_SIZES.map((s) => <option key={s} value={s}>{s} per page</option>)}
        </select>
        {(q || language || license || ageUnit || contribution) && (
          <button className="link" onClick={() => { setQ(''); setLanguage(''); setLicense(''); setAgeUnit(''); setContribution('') }}>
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
              <th className="sortable center" onClick={() => toggleSort('language')}>Language{arrow('language')}</th>
              <th className="sortable center" onClick={() => toggleSort('license')}>License{arrow('license')}</th>
              <th className="sortable nowrap center" onClick={() => toggleSort('pushed')}>Updated{arrow('pushed')}</th>
              <th className="nowrap center">Contribution</th>
              <th className="nowrap center">Public</th>
            </tr>
          </thead>
          <tbody>
            {page?.items.map((r) => (
              <tr key={r.repo_id}>
                <td>
                  <a href={r.url} target="_blank" rel="noreferrer">{r.repo_name}</a>
                  {r.description && <div className="desc">{r.description}</div>}
                </td>
                <td className="center"><span className="chip" style={languageChip(r.language)}>{r.language}</span></td>
                <td className="center"><span className="chip" style={licenseChip(r.license)}>{shortLicense(r.license)}</span></td>
                <td className="nowrap age center">{r.age_value} {r.age_unit}</td>
                <td className="nowrap center"><span
                  className={`chip status-${r.contribution_status || 'unscanned'}`}
                  title={`guide: ${r.guide_source || 'unknown'} · score ${r.contribution_score}/4 · checked ${r.contribution_checked || '—'}`}
                >
                  {r.contribution_status || 'unscanned'}
                </span></td>
                <td className="nowrap center">{r.is_public ? 'Yes' : 'No'}</td>
              </tr>
            ))}
            {page && page.items.length === 0 && (
              <tr><td colSpan={6} className="empty center">No repositories match these filters.</td></tr>
            )}
          </tbody>
        </table>
      </section>

      <footer className="pager">
        <span>
          {loading ? 'Loading…' : page ? `${page.total.toLocaleString()} ${page.total === 1 ? 'row' : 'rows'} · page ${page.page + 1} of ${Math.max(page.total_pages, 1)}` : ''}
        </span>
        <span className="buttons">
          <button disabled={!page || page.page <= 0} onClick={() => setPageIndex((p) => Math.max(0, p - 1))}>Previous</button>
          <button disabled={!page || page.page + 1 >= page.total_pages} onClick={() => setPageIndex((p) => p + 1)}>Next</button>
        </span>
      </footer>

      <section id="contribution-legend" className="legend">
        <h2 className="sub">What “contribution” means here</h2>
        <p className="legendIntro">
          Each repository is probed once for a contribution contract: a published <code>CONTRIBUTING.md</code> (or, failing that, imperative guidance inside the <code>README</code>), a
          <code>CODE_OF_CONDUCT.md</code>, a <code>GOVERNANCE.md</code>, and whether the GitHub issue tracker is
          open. The four signals give a score from 0 to 4, and the score decides the status. The question is not
          whether the code is open — every row here is public and permissively licensed — but whether an
          <strong> outsider has a stated way in</strong>.
        </p>

        <div className="legendGrid">
          {STATUS_DEFS.map((def) => {
            const count = stats?.by_contribution_status?.find((s) => s.label === def.status)?.count
            return (
              <article key={def.status} className={`legendCard status-${def.status}`}>
                <div className="legendHead">
                  <span className={`chip status-${def.status}`}>{def.status}</span>
                  {typeof count === 'number' && <span className="legendCount">{count.toLocaleString()}</span>}
                </div>
                <p className="legendSignals">{def.signals}</p>
                <p>{def.meaning}</p>
              </article>
            )
          })}
        </div>

        <p className="legendFoot">
          Scan produced by <code>tools/scan_contributions.py</code> and stored in the
          <code> contribution_* </code> columns of <code>nasa_github_repositories</code>. Re-running it refreshes
          the status; the shortlist of repositories worth approaching is in
          <a href="../../docs/contributions.md"> docs/contributions.md</a>.
        </p>
      </section>

      <p className="note">
        Age columns are a snapshot of “last updated” at capture time; <code>last_pushed</code> holds the absolute
        timestamp. License labels come from GitHub and are not SPDX identifiers — open the repository before
        assuming terms.
      </p>
    </>
  )
}
