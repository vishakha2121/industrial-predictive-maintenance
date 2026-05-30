import api from './api'

export const anomalyAPI = {
  detect: async (data) => {
    const response = await api.post('/anomaly', data)
    return response
  },

  batchDetect: async (data) => {
    const response = await api.post('/anomaly/batch', data)
    return response
  },

  getHistory: async (machineId, startDate = null, endDate = null, limit = 100) => {
    const params = { limit }
    if (startDate) params.start_date = startDate
    if (endDate) params.end_date = endDate
    const response = await api.get(`/anomaly/history/${machineId}`, { params })
    return response
  },

  getStatistics: async (machineId, days = 30) => {
    const response = await api.get(`/anomaly/statistics/${machineId}`, { params: { days } })
    return response
  },

  acknowledgeAnomaly: async (anomalyId) => {
    const response = await api.post(`/anomaly/acknowledge/${anomalyId}`)
    return response
  },

  resolveAnomaly: async (anomalyId, resolution) => {
    const response = await api.post(`/anomaly/resolve/${anomalyId}`, { resolution })
    return response
  }
}

export default anomalyAPI