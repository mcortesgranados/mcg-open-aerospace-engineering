import { useEffect, useRef } from 'react'
import * as echarts from 'echarts'

/**
 * Thin ECharts wrapper.
 *
 * echarts-for-react is not used: it lags React 19 peer ranges, and the whole job
 * is "init once, setOption on change, resize with the container, dispose on
 * unmount". Initialising in an effect (not useMemo) matters because StrictMode
 * mounts twice in development and a leaked instance leaves a dead canvas.
 */
interface Props {
  option: echarts.EChartsOption
  height?: number
  ariaLabel: string
}

export default function Chart({ option, height = 260, ariaLabel }: Props) {
  const holder = useRef<HTMLDivElement | null>(null)
  const instance = useRef<echarts.ECharts | null>(null)

  useEffect(() => {
    if (!holder.current) return
    const chart = echarts.init(holder.current, undefined, { renderer: 'canvas' })
    instance.current = chart

    const observer = new ResizeObserver(() => chart.resize())
    observer.observe(holder.current)

    return () => {
      observer.disconnect()
      chart.dispose()
      instance.current = null
    }
  }, [])

  useEffect(() => {
    // notMerge keeps a series removed from the new option from lingering
    instance.current?.setOption(option, { notMerge: true })
  }, [option])

  return <div ref={holder} role="img" aria-label={ariaLabel} style={{ width: '100%', height }} />
}
