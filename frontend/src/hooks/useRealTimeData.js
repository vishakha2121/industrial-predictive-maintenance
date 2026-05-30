import { useState, useEffect, useCallback } from 'react'
import { dashboardAPI } from '../services/dashboardAPI'

export const useRealTimeData = (interval = 5000) => {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchData = useCallback(async () => {
    try {
      const metrics = await dashboardAPI.getMetrics()
      const latestSensors = await dashboardAPI.getLatestSensors(10)
      setData({ metrics, latestSensors })
      setError(null)
    } catch (err) {
      setError(err)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    fetchData()
    const timer = setInterval(fetchData, interval)
    return () => clearInterval(timer)
  }, [fetchData, interval])

  return { data, loading, error, refetch: fetchData }
}