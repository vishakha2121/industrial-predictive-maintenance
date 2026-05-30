// Replace the fetchDashboardData function with this:

const fetchDashboardData = async () => {
  setLoading(true)
  try {
    // Fetch metrics
    let metricsRes = null
    try {
      metricsRes = await dashboardAPI.getMetrics()
    } catch (err) {
      console.warn('Metrics API failed, using mock data')
      metricsRes = {
        health_score: 82,
        active_machines: 5,
        total_alerts: 3,
        average_rul: 142,
        alert_level: 'MEDIUM'
      }
    }
    setMetrics(metricsRes)
    
    // Fetch chart data
    try {
      const chartRes = await dashboardAPI.getTimeseries(selectedMachine, 24)
      setChartData(chartRes.sensors || [])
    } catch (err) {
      console.warn('Chart API failed, using mock data')
      setChartData(generateMockChartData())
    }
    
    // Fetch anomalies
    try {
      const anomaliesRes = await dashboardAPI.getRecentAnomalies()
      setAnomalies(anomaliesRes.slice(0, 5))
    } catch (err) {
      console.warn('Anomalies API failed')
      setAnomalies([])
    }
  } catch (error) {
    console.error('Dashboard data error:', error)
    // Set mock data as fallback
    setMetrics({
      health_score: 82,
      active_machines: 5,
      total_alerts: 3,
      average_rul: 142,
      alert_level: 'MEDIUM'
    })
  } finally {
    setLoading(false)
  }
}

// Add this helper function
const generateMockChartData = () => {
  const data = []
  const now = new Date()
  for (let i = 0; i < 24; i++) {
    data.push({
      timestamp: new Date(now.getTime() - (23 - i) * 3600000).toLocaleTimeString(),
      temperature: 75 + Math.random() * 10,
      vibration: 0.4 + Math.random() * 0.5,
      pressure: 101 + Math.random() * 2,
      rpm: 1500 + Math.random() * 100
    })
  }
  return data
}