import type { EChartsOption } from 'echarts'
import { languageChip } from '../palette'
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

const FONT = "'Segoe UI', Arial, sans-serif"

/**
 * Charts 13-24. Kept in their own module so StatsPage stays readable: these are
 * pure option builders over the same consolidated payload, with no state.
 */
export function buildExtra(d: AnalyticsExtended) {
  const base = {
    color: PALETTE,
    textStyle: { fontFamily: FONT, color: '#23272f' },
    tooltip: { trigger: 'item' as const, confine: true },
  }

  /* 13 — elapsed time bins: the count per "N ago" bin plus the cumulative curve */
  const elapsed: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    grid: { left: 44, right: 52, top: 18, bottom: 66 },
    xAxis: {
      type: 'category',
      data: d.elapsed_bins.map((b) => b.label),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, rotate: 40, fontSize: 10, interval: 0 },
    },
    yAxis: [
      { type: 'value', name: 'repositories', nameTextStyle: { fontSize: 10, color: '#90a4ae' }, ...AXIS },
      { type: 'value', name: 'cumulative %', max: 100, nameTextStyle: { fontSize: 10, color: '#90a4ae' }, ...AXIS, splitLine: { show: false } },
    ],
    series: [
      {
        name: 'Repositories',
        type: 'bar',
        barMaxWidth: 30,
        data: d.elapsed_bins.map((b) => ({
          value: b.count,
          itemStyle: { color: b.median_marker ? '#c2185b' : '#1565c0', borderRadius: [3, 3, 0, 0] },
        })),
        label: { show: true, position: 'top', fontSize: 10, color: '#5f6b7a' },
      },
      {
        name: 'Cumulative %',
        type: 'line',
        yAxisIndex: 1,
        smooth: true,
        symbolSize: 5,
        data: d.elapsed_bins.map((b) => b.cumulative_pct),
        lineStyle: { color: '#2e7d32', width: 2 },
        itemStyle: { color: '#2e7d32' },
      },
    ],
  }

  /* 14 — push activity by year */
  const byYear: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 44, right: 14, top: 16, bottom: 42 },
    xAxis: { type: 'category', data: d.by_year.map((y) => y.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, rotate: 40, fontSize: 10 } },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'bar',
      data: d.by_year.map((y) => y.count),
      itemStyle: { color: '#00838f', borderRadius: [3, 3, 0, 0] },
      barMaxWidth: 26,
    }],
  }

  /* 15 — month x year heatmap */
  const heatmap: EChartsOption = {
    ...base,
    tooltip: { formatter: (p: any) => `${d.heatmap.years[p.value[1]]} ${d.heatmap.months[p.value[0]]}: ${p.value[2]}`, confine: true },
    grid: { left: 52, right: 82, top: 12, bottom: 46 },
    xAxis: { type: 'category', data: d.heatmap.months, ...AXIS, splitArea: { show: true } },
    yAxis: { type: 'category', data: d.heatmap.years, ...AXIS, splitArea: { show: true }, axisLabel: { ...AXIS.axisLabel, fontSize: 10 } },
    visualMap: {
      min: 0,
      max: Math.max(1, ...d.heatmap.data.map((c) => c[2])),
      calculable: true,
      orient: 'vertical',
      right: 6,
      top: 'middle',
      itemWidth: 12,
      itemHeight: 96,
      textGap: 6,
      textStyle: { fontSize: 10, color: '#5f6b7a' },
      inRange: { color: ['#eceff1', '#bbdefb', '#64b5f6', '#1565c0', '#0d47a1'] },
    },
    series: [{ type: 'heatmap', data: d.heatmap.data, itemStyle: { borderColor: '#fff', borderWidth: 1 } }],
  }

  /* 16 — cumulative age distribution */
  const ageCurve: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', valueFormatter: (v) => `${Number(v).toFixed(1)} %`, confine: true },
    grid: { left: 46, right: 18, top: 18, bottom: 44 },
    xAxis: {
      type: 'category',
      data: d.age_curve.map((p) => `${p.days}d`),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, fontSize: 9, rotate: 45 },
    },
    yAxis: { type: 'value', max: 100, ...AXIS },
    series: [{
      type: 'line',
      step: 'end',
      symbol: 'circle',
      symbolSize: 4,
      data: d.age_curve.map((p) => p.pct),
      lineStyle: { color: '#7b1fa2', width: 2 },
      itemStyle: { color: '#7b1fa2' },
      areaStyle: { color: 'rgba(123,31,162,0.10)' },
      markLine: {
        silent: true,
        symbol: 'none',
        lineStyle: { color: '#c2185b', type: 'dashed' },
        data: [{ yAxis: 50, label: { formatter: 'median', position: 'insideEndTop', fontSize: 10, color: '#c2185b' } }],
      },
    }],
  }

  /* 17 — elapsed bins x top languages */
  const langs = new Set<string>()
  d.language_by_bucket.forEach((row) => {
    Object.keys(row).forEach((k) => { if (k !== 'label') langs.add(k) })
  })
  const langList = Array.from(langs)
  const limited = langList.filter((l) => l !== 'Other').slice(0, 6)
  const stackKeys = [...limited, 'Other'].filter((k) => langList.includes(k))

  const bucketLang: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 10, color: '#5f6b7a' } },
    grid: { left: 44, right: 14, top: 14, bottom: 84 },
    xAxis: {
      type: 'category',
      data: d.language_by_bucket.map((r) => String(r.label)),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, rotate: 40, fontSize: 9, interval: 0 },
    },
    yAxis: { type: 'value', ...AXIS },
    series: stackKeys.map((key, i) => ({
      name: key,
      type: 'bar' as const,
      stack: 'l',
      barMaxWidth: 34,
      data: d.language_by_bucket.map((r) => Number(r[key] ?? 0)),
      itemStyle: { color: key === 'Other' ? '#b0bec5' : PALETTE[i % PALETTE.length] },
    })),
  }

  /* 18 — license mix among licensed repositories only */
  const licensedOnly = d.by_license.filter((l) => l.label !== 'Not specified')
  const licensedMix: EChartsOption = {
    ...base,
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 10, color: '#5f6b7a' } },
    series: [{
      type: 'pie',
      radius: ['40%', '66%'],
      center: ['50%', '44%'],
      data: licensedOnly.map((l, i) => ({ name: l.label, value: l.count, itemStyle: { color: PALETTE[i % PALETTE.length] } })),
      label: { fontSize: 10, formatter: '{b}\n{c}' },
      labelLine: { length: 8, length2: 6 },
    }],
  }

  /* 19 — language volume vs mean age */
  const scatter: EChartsOption = {
    ...base,
    tooltip: {
      formatter: (p: any) => `${d.language_stats[p.value[3]].label}<br/>${p.value[0]} repos · mean ${p.value[1]} days`,
      confine: true,
    },
    grid: { left: 52, right: 24, top: 18, bottom: 46 },
    xAxis: { type: 'value', name: 'repositories', nameTextStyle: { fontSize: 10, color: '#90a4ae' }, ...AXIS },
    yAxis: { type: 'value', name: 'mean days', nameTextStyle: { fontSize: 10, color: '#90a4ae' }, ...AXIS },
    series: [{
      type: 'scatter',
      symbolSize: (v: number[]) => Math.max(8, Math.sqrt(v[0]) * 2.2),
      data: d.language_stats.map((l, i) => [l.count, l.mean_days, l.label, i]),
      itemStyle: { color: '#1565c0', opacity: 0.75 },
      label: { show: true, position: 'right', fontSize: 9, color: '#5f6b7a', formatter: (p: any) => d.language_stats[p.value[3]].label },
    }],
  }

  /* 20 — license coverage per top language, 100 % stacked */
  const langLicense: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, valueFormatter: (v) => `${Number(v).toFixed(1)} %`, confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    grid: { left: 8, right: 26, top: 12, bottom: 40, containLabel: true },
    xAxis: { type: 'value', max: 100, ...AXIS, axisLabel: { ...AXIS.axisLabel, formatter: '{value}%' } },
    yAxis: {
      type: 'category',
      inverse: true,
      data: d.language_stats.map((l) => `${l.label} (${l.count})`),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, fontSize: 10 },
    },
    series: [
      {
        name: 'Licensed',
        type: 'bar',
        stack: 'x',
        barMaxWidth: 16,
        data: d.language_stats.map((l) => l.licensed_pct),
        itemStyle: { color: '#2e7d32' },
        label: { show: true, position: 'inside', fontSize: 9, color: '#fff', formatter: '{c}%' },
      },
      {
        name: 'Unlicensed',
        type: 'bar',
        stack: 'x',
        barMaxWidth: 16,
        data: d.language_stats.map((l) => Math.round((100 - l.licensed_pct) * 10) / 10),
        itemStyle: { color: '#ef6c00' },
      },
    ],
  }

  /* 21 — reported age unit, verbatim */
  const ageUnit: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 44, right: 14, top: 16, bottom: 40 },
    xAxis: { type: 'category', data: d.by_age_unit.map((u) => u.label), ...AXIS },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'bar',
      data: d.by_age_unit.map((u, i) => ({ value: u.count, itemStyle: { color: PALETTE[i % PALETTE.length], borderRadius: [3, 3, 0, 0] } })),
      barMaxWidth: 40,
      label: { show: true, position: 'top', fontSize: 10, color: '#5f6b7a' },
    }],
  }

  /* 22 — description length */
  const descLength: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 44, right: 14, top: 16, bottom: 44 },
    xAxis: { type: 'category', data: d.desc_length.map((x) => x.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, fontSize: 10 } },
    yAxis: { type: 'value', ...AXIS },
    series: [{
      type: 'bar',
      data: d.desc_length.map((x, i) => ({ value: x.count, itemStyle: { color: i === 0 ? '#c2185b' : '#455a64', borderRadius: [3, 3, 0, 0] } })),
      barMaxWidth: 34,
      label: { show: true, position: 'top', fontSize: 10, color: '#5f6b7a' },
    }],
  }

  /* 23 — language coverage gauge */
  const langGauge: EChartsOption = {
    ...base,
    series: [{
      type: 'gauge',
      startAngle: 210,
      endAngle: -30,
      min: 0,
      max: 100,
      radius: '86%',
      center: ['50%', '58%'],
      progress: { show: true, width: 16, itemStyle: { color: '#1565c0' } },
      axisLine: { lineStyle: { width: 16, color: [[1, '#eceff1']] } },
      axisTick: { show: false },
      splitLine: { length: 10, lineStyle: { color: '#cfd8dc' } },
      axisLabel: { distance: 16, fontSize: 10, color: '#5f6b7a' },
      pointer: { width: 4, itemStyle: { color: '#1565c0' } },
      anchor: { show: true, size: 10, itemStyle: { color: '#1565c0' } },
      detail: { valueAnimation: true, fontSize: 26, color: '#1565c0', offsetCenter: [0, '62%'], formatter: '{value}%' },
      title: { offsetCenter: [0, '86%'], fontSize: 11, color: '#5f6b7a' },
      data: [{ value: d.totals.language_coverage_pct, name: 'with a language' }],
    }],
  }

  /* 24 — coverage funnel */
  const funnel: EChartsOption = {
    ...base,
    tooltip: { formatter: '{b}: {c} repositories', confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 11, color: '#5f6b7a' } },
    series: [{
      type: 'funnel',
      left: '8%',
      right: '8%',
      top: 12,
      bottom: 40,
      minSize: '26%',
      sort: 'none',
      gap: 2,
      label: { position: 'inside', fontSize: 11, color: '#fff', formatter: '{b}\n{c}' },
      itemStyle: { borderColor: '#fff', borderWidth: 1 },
      data: d.coverage_funnel.map((f, i) => ({
        name: f.label,
        value: f.count,
        itemStyle: { color: ['#0d47a1', '#1565c0', '#2e7d32', '#66bb6a'][i] ?? PALETTE[i] },
      })),
    }],
  }

  /* 25 - contribution status distribution */
  const STATUS_COLOURS: Record<string, string> = {
    open: '#2e7d32',
    documented: '#1565c0',
    silent: '#90a4ae',
    gated: '#f9a825',
    closed: '#c62828',
    unscanned: '#e0e0e0',
  }
  const ordered = ['open', 'documented', 'silent', 'gated', 'closed']
  const statusRows = ordered
    .map((s) => ({ label: s, count: d.by_contribution_status.find((x) => x.label === s)?.count ?? 0 }))
    .reverse()

  const contribStatus: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    grid: { left: 8, right: 56, top: 12, bottom: 24, containLabel: true },
    // log scale: 'gated' has 3 repositories against 'silent' at 513, and on a linear
    // axis that bar is a 2 px sliver that reads as zero.
    xAxis: { type: 'log', min: 1, ...AXIS },
    yAxis: { type: 'category', data: statusRows.map((r) => r.label), ...AXIS, axisLabel: { ...AXIS.axisLabel, fontSize: 11 } },
    series: [{
      type: 'bar',
      data: statusRows.map((r) => ({ value: r.count, itemStyle: { color: STATUS_COLOURS[r.label], borderRadius: [0, 3, 3, 0] } })),
      barMaxWidth: 22,
      label: { show: true, position: 'right', fontSize: 10, color: '#5f6b7a', formatter: '{c}' },
    }],
  }

  /* 27 - contribution status by language, stacked */
  const langCols = d.contribution_by_language.languages
  const statusOrder = ['closed', 'gated', 'silent', 'documented', 'open']
  const langRows = statusOrder
    .map((s) => d.contribution_by_language.rows.find((r) => r.label === s))
    .filter((r): r is NonNullable<typeof r> => Boolean(r))

  const contribLang: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    legend: { type: 'scroll', bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 10, color: '#5f6b7a' } },
    grid: { left: 8, right: 24, top: 12, bottom: 56, containLabel: true },
    xAxis: { type: 'value', ...AXIS },
    yAxis: {
      type: 'category',
      data: langRows.map((r) => String(r.label)),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, fontSize: 11 },
    },
    series: langCols.map((lang) => ({
      name: lang,
      type: 'bar' as const,
      stack: 'lang',
      barMaxWidth: 26,
      data: langRows.map((r) => Number(r[lang] ?? 0)),
      // same hue as the chip in the registry table, so colour means one thing across tabs
      itemStyle: { color: languageChip(lang).color as string },
    })),
  }
  /* 26 - contribution status across the elapsed-time bins */
  const contribBucket: EChartsOption = {
    ...base,
    tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' }, confine: true },
    legend: { bottom: 0, itemWidth: 10, itemHeight: 10, textStyle: { fontSize: 10, color: '#5f6b7a' } },
    grid: { left: 44, right: 14, top: 14, bottom: 78 },
    xAxis: {
      type: 'category',
      data: d.contribution_by_bucket.map((r) => String(r.label)),
      ...AXIS,
      axisLabel: { ...AXIS.axisLabel, rotate: 40, fontSize: 9, interval: 0 },
    },
    yAxis: { type: 'value', ...AXIS },
    series: ordered.map((s) => ({
      name: s,
      type: 'bar' as const,
      stack: 'c',
      barMaxWidth: 34,
      data: d.contribution_by_bucket.map((r) => Number(r[s] ?? 0)),
      itemStyle: { color: STATUS_COLOURS[s] },
    })),
  }
  return { elapsed, byYear, heatmap, ageCurve, bucketLang, licensedMix, scatter, langLicense, ageUnit, descLength, langGauge, funnel, contribStatus, contribBucket, contribLang }
}
