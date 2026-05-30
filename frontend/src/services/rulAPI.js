import api from './api'

export const rulAPI = {
  estimate: async (data) => {
    const response = await api.post('/rul', data)
    return response
  },

  estimateLSTM: async (data) => {
    const response = await api.post('/rul/lstm', data)
    return response
  },

  getHistory: async (machineId, limit = 50) => {
    const response = await api.get(`/rul/history/${machineId}`, { params: { limit } })
    return response
  },

  getForecast: async (machineId, horizon = 100) => {
    const response = await api.get(`/rul/forecast/${machineId}`, { params: { horizon } })
    return response
  },

  getDegradationRate: async (machineId) => {
    const response = await api.get(`/rul/degradation/${machineId}`)
    return response
  },

  compareEstimates: async (machineId) => {
    const response = await api.get(`/rul/compare/${machineId}`)
    return response
  }
}

export default rulAPI