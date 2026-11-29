import { useEffect, useMemo, useState } from 'react'
import type { EChartsOption } from 'echarts'
import { fetchAnalytics } from '../api'
import Chart from '../components/Chart'
import { buildExtra } from '../charts/extra'
import { registerLanguages } from '../palette'
import type { AnalyticsExtended } from '../types'

const PALETTE = [
  '#1565c0', '#2e7d32', '#7b1fa2', '#ef6c00', '#00838f',
  '#c2185b', '#5e35b1', '#f9a825', '#00695c', '#455a64', '#ad1457', '#0277bd',
]

const AXIS = {
  axisLine: { lineStyle: { color: '#cfd8dc' } },
  axisLabel: { color: '#5f6b7a', fontSize: 11 },
  splitLine: { lineStyle: { color: '#eceff1' } },
}

const short = (s: string, n = 18) => (s.length > n ? `${s.slice(0, n - 1)}…` : s)

export default function StatsPage() {
  const [data, setData] = useState<AnalyticsExtended | null>(null)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const controller = new AbortController()
    fetchAnalytics(controller.signal)
      .then((d) => {
        registerLanguages(d.by_language.map((l) => l.label))
        setData(d)
      })
      .catch((e: unknown) => {
        if ((e as Error).name !== 'AbortError') setError(String((e as Error).message))
      })
    return () => controller.abort()
  }, [])

  const o = useMemo(() => (data ? buildOptions(data) : null), [data])
  const x = useMemo(() => (data ? buildExtra(data) : null), [data])

  if (error) return <div className="error">Could not load statistics: {error}</div>
  if (!data || !o || !x) return <p className="snapshot">Loading consolidated statistics…</p>

  const { totals } = data
  const reference = data.reference_time.replace('T', ' ').slice(0, 16)

  return (
    <>
      <p className="snapshot">
        Reference instant <strong>{reference}</strong> · {totals.repositories} repositories · mean age{' '}
        <strong>{totals.mean_age_days.toLocaleString()} days</strong> · 27 charts over 5 consolidated tables
      </p>

      <section className="kpis">
        <div className="kpi"><b>{totals.repositories}</b><span>repositories</span></div>
        <div className="kpi"><b>{totals.license_coverage_pct}%</b><span>with a license label ({totals.with_license})</span></div>
        <div className="kpi warn"><b>{100 - totals.license_coverage_pct}%</b><span>unlabelled ({totals.repositories - totals.with_license})</span></div>
        <div className="kpi"><b>{totals.language_coverage_pct}%</b><span>with a language ({totals.with_language})</span></div>
        <div className="kpi"><b>{Math.round(totals.mean_age_days / 365 * 10) / 10}</b><span>mean years since last push</span></div>
      </section>

      <div className="chartGrid">
        <Card title="1 · Language distribution" hint={`Top 15 of ${data.by_language.length} languages`}>
          <Chart option={o.languages} height={300} ariaLabel="Bar chart of repositories per language" />
        </Card>
        <Card title="2 · License distribution" hint={`${data.by_license.length} distinct labels`}>
          <Chart option={o.licenses} height={300} ariaLabel="Doughnut chart of license distribution" />
        </Card>
        <Card title="3 · License coverage" hint="Declared vs not specified">
          <Chart option={o.licenseCoverage} height={260} ariaLabel="Doughnut chart of license coverage" />
        </Card>
        <Card title="4 · Language coverage" hint="Detected vs not specified">
          <Chart option={o.languageCoverage} height={260} ariaLabel="Doughnut chart of language coverage" />
        </Card>
        <Card title="5 · Age buckets" hint="Time since last push, binned">
          <Chart option={o.buckets} height={280} ariaLabel="Bar chart of age buckets" />
        </Card>
        <Card title="6 · Pushes per month" hint="Last 24 months, zero-filled">
          <Chart option={o.months} height={280} ariaLabel="Line chart of pushes per month" />
        </Card>
        <Card title="7 · Most recently pushed" hint="12 repositories, days since push">
          <Chart option={o.recent} height={320} ariaLabel="Bar chart of most recently pushed repositories" />
        </Card>
        <Card title="8 · Least recently pushed" hint="12 repositories, days since push">
          <Chart option={o.oldest} height={320} ariaLabel="Bar chart of least recently pushed repositories" />
        </Card>
        <Card title="9 · Mean age by language" hint="Languages with at least 5 repositories">
          <Chart option={o.meanAge} height={320} ariaLabel="Bar chart of mean age by language" />
        </Card>
        <Card title="10 · License status by age bucket" hint="Stacked: licensed vs unlicensed">
          <Chart option={o.stacked} height={300} ariaLabel="Stacked bar chart of license status by age bucket" />
        </Card>
        <Card title="11 · Language treemap" hint="Area proportional to repository count">
          <Chart option={o.treemap} height={300} ariaLabel="Treemap of languages by repository count" />
        </Card>
        <Card title="12 · License coverage gauge" hint="Share of repositories with a label">
          <Chart option={o.gauge} height={300} ariaLabel="Gauge of license coverage" />
        </Card>
        <Card title="13 · Elapsed time bins" hint="Repositories per N-ago bin, with the cumulative share — table 1">
          <Chart option={x.elapsed} height={330} ariaLabel="Bar and line chart of repositories by elapsed time" />
        </Card>
        <Card title="14 · Pushes by year" hint={`${data.by_year.length} calendar years of activity`}>
          <Chart option={x.byYear} height={300} ariaLabel="Bar chart of pushes by year" />
        </Card>
        <Card title="15 · Month × year heatmap" hint="When the last push happened, by calendar cell">
          <Chart option={x.heatmap} height={330} ariaLabel="Heatmap of pushes by month and year" />
        </Card>
        <Card title="16 · Cumulative age distribution" hint="Share of repositories at most N days old">
          <Chart option={x.ageCurve} height={300} ariaLabel="Line chart of cumulative age distribution" />
        </Card>
        <Card title="17 · Elapsed bins by language" hint="Top 6 languages stacked across the bins">
          <Chart option={x.bucketLang} height={330} ariaLabel="Stacked bar chart of elapsed bins by language" />
        </Card>
        <Card title="18 · License mix among licensed only" hint={`${data.totals.with_license} repositories, excluding Not specified`}>
          <Chart option={x.licensedMix} height={300} ariaLabel="Doughnut chart of license mix among licensed repositories" />
        </Card>
        <Card title="19 · Volume vs mean age" hint="Top 10 languages: repositories against mean days">
          <Chart option={x.scatter} height={300} ariaLabel="Scatter chart of language volume against mean age" />
        </Card>
        <Card title="20 · License coverage per language" hint="100 % stacked, top 10 languages">
          <Chart option={x.langLicense} height={330} ariaLabel="Stacked bar chart of license coverage per language" />
        </Card>
        <Card title="21 · Reported age unit" hint="The age_unit column exactly as stored">
          <Chart option={x.ageUnit} height={280} ariaLabel="Bar chart of reported age units" />
        </Card>
        <Card title="22 · Description length" hint="Empty descriptions highlighted">
          <Chart option={x.descLength} height={280} ariaLabel="Bar chart of description length distribution" />
        </Card>
        <Card title="23 · Language coverage gauge" hint="Share of repositories with a detected language">
          <Chart option={x.langGauge} height={300} ariaLabel="Gauge of language coverage" />
        </Card>
        <Card title="24 · Coverage funnel" hint="All to has language to has license to has both">
          <Chart option={x.funnel} height={300} ariaLabel="Funnel chart of metadata coverage" />
        </Card>        <Card title="25 · Contribution status" hint="How many repositories an outsider can actually act on — log scale">
          <Chart option={x.contribStatus} height={280} ariaLabel="Bar chart of contribution status distribution" />
        </Card>
        <Card title="26 · Contribution status by age" hint="Stacked across the elapsed-time bins">
          <Chart option={x.contribBucket} height={330} ariaLabel="Stacked bar chart of contribution status by age bucket" />
        </Card>        <Card title="27 · Contribution status by language" hint="Stacked; the top eight languages carry their own colour, the rest fold into Other">
          <Chart option={x.contribLang} height={300} ariaLabel="Stacked bar chart of contribution status by language" />
        </Card>      </div>

      <h2 className="sub">Consolidated table 1 — repositories by elapsed time</h2>
      <div className="tableWrap">
        <table>
          <thead>
            <tr>
              <th>Modified</th><th className="right">Repositories</th><th className="right">Share</th>
              <th className="right">Cumulative</th><th className="right">Licensed</th><th className="right">% licensed</th>
            </tr>
          </thead>
          <tbody>
            {data.elapsed_bins.map((b) => (
              <tr key={b.label} className={b.median_marker ? 'median' : undefined}>
                <td>{b.label}{b.median_marker && <span className="chip median">median</span>}</td>
                <td className="right num">{b.count}</td>
                <td className="right num">{b.pct.toFixed(1)}%</td>
                <td className="right num">{b.cumulative_pct.toFixed(1)}%</td>
                <td className="right num">{b.licensed}</td>
                <td className="right num">{b.count ? ((b.licensed * 100) / b.count).toFixed(1) : '0.0'}%</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <h2 className="sub">Consolidated table 2 — license</h2>
      <div className="tableWrap">
        <table>
          <thead>
            <tr><th>License label</th><th className="right">Repositories</th><th className="right">Share</th><th style={{ width: '40%' }}>Distribution</th></tr>
          </thead>
          <tbody>
            {data.by_license.map((l) => {
              const pct = totals.repositories ? (l.count * 100) / totals.repositories : 0
              return (
                <tr key={l.label}>
                  <td>{l.label}</td>
                  <td className="right num">{l.count}</td>
                  <td className="right num">{pct.toFixed(1)}%</td>
                  <td><span className="bar" style={{ width: `${Math.max(pct, 0.6)}%` }} /></td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>

      <h2 className="sub">Consolidated table 3 — age bucket × license</h2>
      <div className="tableWrap">
        <table>
          <thead>
            <tr>
              <th>Age bucket</th><th className="right">Licensed</th><th className="right">Unlicensed</th>
              <th className="right">Total</th><th className="right">% licensed</th>
            </tr>
          </thead>
          <tbody>
            {data.license_by_age_bucket.map((b) => {
              const total = b.licensed + b.unlicensed
              return (
                <tr key={b.label}>
                  <td>{b.label}</td>
                  <td className="right num">{b.licensed}</td>
                  <td className="right num">{b.unlicensed}</td>
                  <td className="right num">{total}</td>
                  <td className="right num">{total ? ((b.licensed * 100) / total).toFixed(1) : '0.0'}%</td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>

      <h2 className="sub">Consolidated table 4 — contribution status × elapsed time</h2>
      <div className="tableWrap">
        <table>
          <thead>
            <tr>
              <th>Status</th>
              {data.contribution_by_bucket.map((b) => <th key={String(b.label)} className="right smallTh">{String(b.label)}</th>)}
              <th className="right">Total</th>
            </tr>
          </thead>
          <tbody>
            {(['open', 'documented', 'silent', 'gated', 'closed'] as const).map((s) => {
              const total = data.contribution_by_bucket.reduce((sum, b) => sum + Number(b[s] ?? 0), 0)
              return (
                <tr key={s}>
                  <td><span className={`chip status-${s}`}>{s}</span></td>
                  {data.contribution_by_bucket.map((b) => {
                    const value = Number(b[s] ?? 0)
                    return <td key={String(b.label)} className={value ? 'right num' : 'right num zero'}>{value || '·'}</td>
                  })}
                  <td className="right num"><strong>{total}</strong></td>
                </tr>
              )
            })}
            <tr className="total">
              <td>Total</td>
              {data.contribution_by_bucket.map((b) => {
                const rowTotal = ['open', 'documented', 'silent', 'gated', 'closed']
                  .reduce((sum, s) => sum + Number(b[s] ?? 0), 0)
                return <td key={String(b.label)} className="right num">{rowTotal}</td>
              })}
              <td className="right num">{data.contribution_by_bucket.reduce((sum, b) =>
                sum + ['open', 'documented', 'silent', 'gated', 'closed'].reduce((s2, s) => s2 + Number(b[s] ?? 0), 0), 0)}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <h2 className="sub">Consolidated table 5 — contribution status × language</h2>
      <div className="tableWrap">
        <table>
          <thead>
            <tr>
              <th>Status</th>
              {data.contribution_by_language.languages.map((lang) => (
                <th key={lang} className="right smallTh">{lang === 'Not specified' ? 'n/s' : lang}</th>
              ))}
              <th className="right">Total</th>
            </tr>
          </thead>
          <tbody>
            {data.contribution_by_language.rows
              .filter((r) => r.total > 0)
              .map((r) => (
                <tr key={r.label}>
                  <td><span className={`chip status-${r.label}`}>{r.label}</span></td>
                  {data.contribution_by_language.languages.map((lang) => {
                    const value = Number(r[lang] ?? 0)
                    return <td key={lang} className={value ? 'right num' : 'right num zero'}>{value || '·'}</td>
                  })}
                  <td className="right num"><strong>{r.total}</strong></td>
                </tr>
              ))}
            <tr className="total">
              <td>Total</td>
              {data.contribution_by_language.languages.map((lang) => (
                <td key={lang} className="right num">
                  {data.contribution_by_language.rows.reduce((sum, r) => sum + Number(r[lang] ?? 0), 0)}
                </td>
              ))}
              <td className="right num">
                {data.contribution_by_language.rows.reduce((sum, r) => sum + r.total, 0)}
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <p className="note">
        Ages are measured from <code>last_pushed</code> to the snapshot instant, not to “now”, so the figures do not
        drift between reloads. Buckets: &lt;1 day, 1–7, 8–30, 31–90, 91–365, &gt;1 year. “Not specified” is GitHub’s
        own absence of a license file or language, not a judgement about the code.
      </p>
    </>
  )
}

function Card({ title, hint, children }: { title: string; hint: string; children: React.ReactNode }) {
  return (
    <article className="chartCard">
      <h3>{title}</h3>
      <p className="hint">{hint}</p>
      {children}
    </article>
  )
}

/** Turns the consolidated payload into twelve ECharts option objects. */
function buildOptions(d: AnalyticsExtended) {
  const base = {
    color: PALETTE,
    textStyle: { fontFamily: "'Segoe UI', Arial, sans-serif", color: '#23272f' },
    tooltip: { trigger: 'item' as const, confine: true },
  }

  const languages: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 44, right: 12, top: 16, bottom: 96 },
    xAxis: {
      type: 'category',
      data: d.by_language.slice(0, 15).map((x) => x.label),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, rotate: 42, interval: 0, fontSize: 10 },
    },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'bar',
      data: d.by_language.slice(0, 15).map((x) => x.count),
      itemStyle: { color: '#1565c0', borderRadius: [3, 3, 0, 0] },
      barMaxWidth: 26,
    }],
  }

  const licenses: EChartsOption = {
    ...base,
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    series: [{
      type: 'pie',
      radius: ['42%', '68%'],
      center: ['50%', '44%'],
      data: d.by_license.map((x, i) => ({ name: short(x.label, 22), value: x.count, itemStyle: { color: PALETTE[i % PALETTE.length] } })),
      label: { fontSize: 10, formatter: '{b}\n{c}' },
      labelLine: { length: 8, length2: 6 },
    }],
  }

  const coverage = (withCount: number, missing: number): EChartsOption => ({
    ...base,
    tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)', confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    series: [{
      type: 'pie',
      radius: ['50%', '72%'],
      center: ['50%', '45%'],
      data: [
        { name: 'Declared', value: withCount, itemStyle: { color: '#2e7d32' } },
        { name: 'Not specified', value: missing, itemStyle: { color: '#e0e0e0' } },
      ],
      label: { fontSize: 11, formatter: '{d}%' },
    }],
  })

  const buckets: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 44, right: 12, top: 16, bottom: 54 },
    xAxis: { type: 'category', data: d.age_buckets.map((x) => x.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, fontSize: 10 } },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'bar',
      data: d.age_buckets.map((x, i) => ({ value: x.count, itemStyle: { color: PALETTE[i % PALETTE.length], borderRadius: [3, 3, 0, 0] } })),
      barMaxWidth: 44,
      label: { show: true, position: 'top', fontSize: 10, color: '#5f6b7a' },
    }],
  }

  const months: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', confine: true },
    grid: { left: 44, right: 16, top: 18, bottom: 46 },
    xAxis: { type: 'category', data: d.pushes_by_month.map((x) => x.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, rotate: 45, fontSize: 10 } },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'line',
      smooth: true,
      symbol: 'none',
      data: d.pushes_by_month.map((x) => x.count),
      lineStyle: { color: '#1565c0', width: 2 },
      areaStyle: { color: 'rgba(21,101,192,0.14)' },
    }],
  }

  const horizontal = (rows: { label: string; days: number }[], colour: string, name: string): EChartsOption => ({
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, valueFormatter: (v) => `${Number(v).toFixed(1)} days`, confine: true },
    grid: { left: 8, right: 44, top: 10, bottom: 10, containLabel: true },
    xAxis: { type: 'value', ...AXIS },
    yAxis: {
      type: 'category',
      inverse: true,
      data: rows.map((r) => short(r.label, 24)),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, fontSize: 10 },
    },
    series: [{
      type: 'bar',
      name,
      data: rows.map((r) => Math.round(r.days * 10) / 10),
      itemStyle: { color: colour, borderRadius: [0, 3, 3, 0] },
      barMaxWidth: 14,
    }],
  })

  const meanAge: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, valueFormatter: (v) => `${Number(v).toFixed(0)} days`, confine: true },
    grid: { left: 8, right: 44, top: 10, bottom: 10, containLabel: true },
    xAxis: { type: 'value', ...AXIS },
    yAxis: {
      type: 'category',
      inverse: true,
      data: d.mean_age_days_by_language.map((x) => `${x.label} (${x.count})`),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, fontSize: 10 },
    },
    series: [{
      type: 'bar',
      data: d.mean_age_days_by_language.map((x) => Math.round(x.mean_days)),
      itemStyle: { color: '#7b1fa2', borderRadius: [0, 3, 3, 0] },
      barMaxWidth: 14,
    }],
  }

  const stacked: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    grid: { left: 44, right: 12, top: 16, bottom: 62 },
    xAxis: { type: 'category', data: d.license_by_age_bucket.map((x) => x.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, fontSize: 10 } },
    yAxis: { type: 'value', ...AXIS },
    series: [
      { name: 'Licensed', type: 'bar', stack: 'l', data: d.license_by_age_bucket.map((x) => x.licensed), itemStyle: { color: '#2e7d32' }, barMaxWidth: 46 },
      { name: 'Unlicensed', type: 'bar', stack: 'l', data: d.license_by_age_bucket.map((x) => x.unlicensed), itemStyle: { color: '#ef6c00' }, barMaxWidth: 46 },
    ],
  }

  const treemap: EChartsOption = {
    ...base,
    tooltip: { formatter: '{b}: {c} repositories', confine: true },
    series: [{
      type: 'treemap',
      roam: false,
      nodeClick: false,
      breadcrumb: { show: false },
      itemStyle: { borderColor: '#fff', borderWidth: 2, gapWidth: 2 },
      label: { fontSize: 11, color: '#fff', formatter: '{b}\n{c}' },
      data: d.by_language.slice(0, 12).map((x, i) => ({
        name: x.label,
        value: x.count,
        itemStyle: { color: PALETTE[i % PALETTE.length] },
      })),
    }],
  }

  const gauge: EChartsOption = {
    ...base,
    series: [{
      type: 'gauge',
      startAngle: 210,
      endAngle: -30,
      min: 0,
      max: 100,
      radius: '86%',
      center: ['50%', '58%'],
      progress: { show: true, width: 16, itemStyle: { color: '#2e7d32' } },
      axisLine: { lineStyle: { width: 16, color: [[1, '#eceff1']] } },
      axisTick: { show: false },
      splitLine: { length: 10, lineStyle: { color: '#cfd8dc' } },
      axisLabel: { distance: 16, fontSize: 10, color: '#5f6b7a' },
      pointer: { width: 4, itemStyle: { color: '#2e7d32' } },
      anchor: { show: true, size: 10, itemStyle: { color: '#2e7d32' } },
      detail: { valueAnimation: true, fontSize: 26, color: '#1565c0', offsetCenter: [0, '62%'], formatter: '{value}%' },
      title: { offsetCenter: [0, '86%'], fontSize: 11, color: '#5f6b7a' },
      data: [{ value: d.totals.license_coverage_pct, name: 'with a license label' }],
    }],
  }

  return {
    languages,
    licenses,
    licenseCoverage: coverage(d.totals.with_license, d.totals.repositories - d.totals.with_license),
    languageCoverage: coverage(d.totals.with_language, d.totals.repositories - d.totals.with_language),
    buckets,
    months,
    recent: horizontal(d.recent, '#00838f', 'days since push'),
    oldest: horizontal(d.oldest, '#c2185b', 'days since push'),
    meanAge,
    stacked,
    treemap,
    gauge,
  }
}
