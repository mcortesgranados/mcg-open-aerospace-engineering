import { lazy, Suspense, useState } from 'react'
import RecentPage from './pages/RecentPage'
import RegistryPage from './pages/RegistryPage'
// ECharts is ~1 MB; loading it only when the Statistics tab opens keeps the
// registry view fast on a cold start.
const StatsPage = lazy(() => import('./pages/StatsPage'))

type Tab = 'registry' | 'recent' | 'stats'

export default function App() {
  const [tab, setTab] = useState<Tab>('registry')

  return (
    <div className="shell">
      <header className="hero">
        <div>
          <div className="eyebrow">Open Aerospace Engineering · Project 05</div>
          <h1>NASA repository registry</h1>
          <p className="lead">
            Read-only view of the <code>nasa</code> GitHub organisation, served by a Spring Boot API over the
            MS Access table <code>nasa_github_repositories</code>.
          </p>
        </div>
        <nav className="tabs" role="tablist" aria-label="Views">
          <button
            role="tab"
            aria-selected={tab === 'registry'}
            className={tab === 'registry' ? 'tab active' : 'tab'}
            onClick={() => setTab('registry')}
          >
            Registry
          </button>
          <button
            role="tab"
            aria-selected={tab === 'recent'}
            className={tab === 'recent' ? 'tab active' : 'tab'}
            onClick={() => setTab('recent')}
          >
            Recent (4 months)
          </button>
          <button
            role="tab"
            aria-selected={tab === 'stats'}
            className={tab === 'stats' ? 'tab active' : 'tab'}
            onClick={() => setTab('stats')}
          >
            Statistics
          </button>
        </nav>
      </header>

      <Suspense fallback={<p className="snapshot">Loading charts…</p>}>
        {tab === 'registry' && <RegistryPage />}
        {tab === 'recent' && <RecentPage />}
        {tab === 'stats' && <StatsPage />}
      </Suspense>
    </div>
  )
}
