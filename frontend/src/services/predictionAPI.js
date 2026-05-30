import api from './api'

export const predictionAPI = {
  predict: async (data) => {
    const response = await api.post('/predict', data)
    return response
  },

  batchPredict: async (data) => {
    const response = await api.post('/predict/batch', data)
    return response
  },

  getHistory: async (machineId, limit = 100) => {
    const response = await api.get(`/predict/history/${machineId}`, { params: { limit } })
    return response
  },

  getHealthTrend: async (machineId, days = 7) => {
    const response = await api.get(`/predict/trend/${machineId}`, { params: { days } })
    return response
  },

  compareModels: async (data) => {
    const response = await api.post('/predict/compare', data)
    return response
  }
}

export default predictionAPI