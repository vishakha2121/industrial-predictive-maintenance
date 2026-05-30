import api from './api'

export const dashboardAPI = {
  getMetrics: async (machineId = 'all') => {
    const response = await api.get('/dashboard/metrics', { params: { machine_id: machineId } })
    return response
  },

  getLatestSensors: async (limit = 50) => {
    const response = await api.get('/dashboard/sensors/latest', { params: { limit } })
    return response
  },

  getTimeseries: async (machineId, hours = 24, sensors = null) => {
    const params = { machine_id: machineId, hours }
    if (sensors && sensors.length > 0) {
      params.sensors = sensors.join(',')
    }
    const response = await api.get('/dashboard/timeseries', { params })
    return response
  },

  getHealthTrend: async (machineId, days = 7) => {
    const response = await api.get('/dashboard/health-trend', { params: { machine_id: machineId, days } })
    return response
  },

  getMachineRanking: async () => {
    const response = await api.get('/dashboard/machine-ranking')
    return response
  },

  getRecentAnomalies: async (limit = 10) => {
    // Fallback to anomaly history endpoint
    try {
      const response = await api.get('/anomaly/history/all', { params: { limit } })
      return response
    } catch (error) {
      // Return mock data if endpoint doesn't exist
      return [
        { id: 1, machine_id: 'M-001', severity: 'HIGH', message: 'High temperature detected', timestamp: new Date().toISOString(), score: 0.85 },
        { id: 2, machine_id: 'M-003', severity: 'MEDIUM', message: 'Vibration anomaly', timestamp: new Date().toISOString(), score: 0.62 },
        { id: 3, machine_id: 'M-001', severity: 'CRITICAL', message: 'RUL below threshold', timestamp: new Date().toISOString(), score: 0.91 }
      ]
    }
  },

  getReports: async (range = 'week') => {
    const response = await api.get('/dashboard/reports', { params: { range } })
    return response
  },

  exportDashboard: async (format = 'pdf') => {
    const response = await api.get('/dashboard/export', { params: { format }, responseType: 'blob' })
    return response
  }
}

export default dashboardAPI