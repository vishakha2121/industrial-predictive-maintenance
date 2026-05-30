import { useState, useEffect, useCallback } from 'react'
import { dashboardAPI } from '../services/dashboardAPI'

export const useChartData = (machineId, hours = 24, sensors = ['temperature', 'vibration', 'pressure', 'rpm']) => {
  const [chartData, setChartData] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const fetchChartData = useCallback(async () => {
    try {
      const response = await dashboardAPI.getTimeseries(machineId, hours, sensors)
      const formattedData = response.timestamps.map((timestamp, idx) => {
        const point = { timestamp }
        sensors.forEach(sensor => {
          point[sensor] = response.sensors[sensor]?.[idx] || 0
        })
        return point
      })
      setChartData(formattedData)
      setError(null)
    } catch (err) {
      setError(err)
    } finally {
      setLoading(false)
    }
  }, [machineId, hours, sensors])

  useEffect(() => {
    fetchChartData()
  }, [fetchChartData])

  return { chartData, loading, error, refetch: fetchChartData }
}