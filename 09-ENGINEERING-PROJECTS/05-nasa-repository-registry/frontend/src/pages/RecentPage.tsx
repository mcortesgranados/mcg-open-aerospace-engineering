import { useEffect, useMemo, useState } from 'react'
import { fetchRepositories } from '../api'
import { languageChip, licenseChip, shortLicense } from '../palette'
import type { Page, Repository } from '../types'

const WINDOW_DAYS = 122 // four months, at 30.44 days per month
const PAGE_SIZE = 50

/**
 * Repositories pushed within the last four months, measured against the snapshot
 * instant rather than "now" — the table is a fixed capture, so a rolling window
 * would slowly empty itself without any new data.
 */
export default function RecentPage() {
  const [page, setPage] = useState<Page<Repository> | null>(null)
  const [pageIndex, setPageIndex] = useState(0)
  const [openInWindow, setOpenInWindow] = useState<number | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const controller = new AbortController()
    setLoading(true)
    fetchRepositories(
      {
        q: '', language: '', license: '', ageUnit: '', contributionStatus: '',
        recentDays: WINDOW_DAYS, sort: 'pushed', dir: 'desc',
        page: pageIndex, size: PAGE_SIZE,
      },
      controller.signal,
    )
      .then((p) => { setPage(p); setError(null) })
      .catch((e: unknown) => {
        if ((e as Error).name !== 'AbortError') setError(String((e as Error).message))
      })
      .finally(() => setLoading(false))
    return () => controller.abort()
  }, [pageIndex])

  // The neighbouring KPIs describe the whole window, so this one must too: a count
  // taken from page.items changed silently as you paged.
  useEffect(() => {
    const controller = new AbortController()
    fetchRepositories(
      {
        q: '', language: '', license: '', ageUnit: '', contributionStatus: 'open',
        recentDays: WINDOW_DAYS, sort: 'pushed', dir: 'desc', page: 0, size: 1,
      },
      controller.signal,
    )
      .then((p) => setOpenInWindow(p.total))
      .catch(() => setOpenInWindow(null))
    return () => controller.abort()
  }, [])

  const snapshot = useMemo(() => {
    const raw = page?.items.find((r) => r.captured_on)?.captured_on
    return raw ? raw.replace('T', ' ').slice(0, 10) : '—'
  }, [page])



  return (
    <>
      <p className="snapshot">
        Pushed within the last <strong>{WINDOW_DAYS} days</strong> of the snapshot (<strong>{snapshot}</strong>) ·
        newest first
      </p>

      {page && (
        <section className="kpis">
          <div className="kpi"><b>{page.total}</b><span>repositories in the window</span></div>
          <div className="kpi"><b>{Math.round((page.total / 636) * 100)}%</b><span>of the 636 captured</span></div>
          <div className="kpi"><b>{openInWindow ?? "—"}</b><span>open to contributions, same window</span></div>
          <div className="kpi"><b>{WINDOW_DAYS}</b><span>days, measured from the snapshot</span></div>
        </section>
      )}

      {error && <div className="error">Could not load: {error}</div>}

      <section className="tableWrap" style={{ marginTop: 12 }}>
        <table>
          <thead>
            <tr>
              <th>Repository</th>
              <th className="center">Language</th>
              <th className="center">License</th>
              <th className="center nowrap">Pushed</th>
              <th className="center nowrap">Contribution</th>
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
                <td className="center nowrap age">{r.age_value} {r.age_unit} ago</td>
                <td className="center nowrap">
                  <span className={`chip status-${r.contribution_status || 'unscanned'}`}>
                    {r.contribution_status || 'unscanned'}
                  </span>
                </td>
              </tr>
            ))}
            {page && page.items.length === 0 && (
              <tr><td colSpan={5} className="empty center">Nothing pushed in this window.</td></tr>
            )}
          </tbody>
        </table>
      </section>

      <footer className="pager">
        <span>
          {loading ? 'Loading…' : page ? `${page.total} repositories · page ${page.page + 1} of ${Math.max(page.total_pages, 1)}` : ''}
        </span>
        <span className="buttons">
          <button disabled={!page || page.page <= 0} onClick={() => setPageIndex((p) => Math.max(0, p - 1))}>Previous</button>
          <button disabled={!page || page.page + 1 >= page.total_pages} onClick={() => setPageIndex((p) => p + 1)}>Next</button>
        </span>
      </footer>

      <p className="note">
        The window is relative to the snapshot, not to today: the registry is a fixed capture of
        <code> last_pushed</code>, so a rolling window would shrink as real time passes without any new data.
        “Pushed” is GitHub&apos;s last-push timestamp, which includes any branch update.
      </p>
    </>
  )
}
