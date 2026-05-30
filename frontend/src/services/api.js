import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token')
      window.location.href = '/login'
    }
    return Promise.reject(error.response?.data || error)
  }
)

// API Services
export const predictionAPI = {
  predict: (data) => api.post('/predict', data),
  batchPredict: (data) => api.post('/predict/batch', data),
  getHistory: (machineId, limit = 100) => api.get(`/predict/history/${machineId}`, { params: { limit } })
}

export const rulAPI = {
  estimate: (data) => api.post('/rul', data),
  estimateLSTM: (data) => api.post('/rul/lstm', data),
  getHistory: (machineId, limit = 50) => api.get(`/rul/history/${machineId}`, { params: { limit } })
}

export const anomalyAPI = {
  detect: (data) => api.post('/anomaly', data),
  batchDetect: (data) => api.post('/anomaly/batch', data),
  getHistory: (machineId, params) => api.get(`/anomaly/history/${machineId}`, { params }),
  getStats: (machineId, days = 30) => api.get(`/anomaly/statistics/${machineId}`, { params: { days } })
}

export const dashboardAPI = {
  getMetrics: (machineId = 'all') => api.get('/dashboard/metrics', { params: { machine_id: machineId } }),
  getLatestSensors: (limit = 50) => api.get('/dashboard/sensors/latest', { params: { limit } }),
  getTimeseries: (machineId, hours = 24, sensors = null) => 
    api.get('/dashboard/timeseries', { params: { machine_id: machineId, hours, sensors: sensors?.join(',') } }),
  getHealthTrend: (machineId, days = 7) => api.get('/dashboard/health-trend', { params: { machine_id: machineId, days } }),
  getMachineRanking: () => api.get('/dashboard/machine-ranking'),
  getReports: (range = 'week') => api.get('/dashboard/reports', { params: { range } })
}

export const uploadAPI = {
  uploadCSV: (formData) => api.post('/upload/csv', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  }),
  uploadJSON: (data, machineId) => api.post('/upload/json', data, { params: { machine_id: machineId } }),
  batchProcess: (formData) => api.post('/upload/batch-process', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

export const simulationAPI = {
  start: (machineId, interval = 1, duration = 0) => 
    api.post('/simulation/start', null, { params: { machine_id: machineId, interval_seconds: interval, duration_minutes: duration } }),
  stop: (machineId) => api.post('/simulation/stop', null, { params: { machine_id: machineId } }),
  getStatus: (machineId) => api.get(`/simulation/status/${machineId}`),
  getAll: () => api.get('/simulation/all'),
  generateBatch: (machineId, count = 100, saveToDb = false) => 
    api.post('/simulation/generate-batch', null, { params: { machine_id: machineId, num_readings: count, save_to_db: saveToDb } })
}

export default api