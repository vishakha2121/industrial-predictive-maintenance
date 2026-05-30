export const APP_NAME = 'Industrial Predictive Maintenance'
export const APP_VERSION = '1.0.0'

export const API_ENDPOINTS = {
  PREDICTION: '/api/v1/predict',
  RUL: '/api/v1/rul',
  ANOMALY: '/api/v1/anomaly',
  DASHBOARD: '/api/v1/dashboard',
  UPLOAD: '/api/v1/upload',
  SIMULATION: '/api/v1/simulation'
}

export const RISK_LEVELS = {
  LOW: { label: 'Low Risk', color: 'green', threshold: 0.3 },
  MEDIUM: { label: 'Medium Risk', color: 'yellow', threshold: 0.7 },
  HIGH: { label: 'High Risk', color: 'red', threshold: 1.0 }
}

export const MAINTENANCE_URGENCY = {
  LOW: { label: 'Normal', color: 'green', days: 30 },
  MEDIUM: { label: 'Plan Soon', color: 'yellow', days: 14 },
  HIGH: { label: 'Schedule Now', color: 'orange', days: 7 },
  CRITICAL: { label: 'Immediate Action', color: 'red', days: 1 }
}

export const SENSOR_TYPES = [
  { id: 'temperature', name: 'Temperature', unit: '°C', min: 60, max: 120, normal: 75 },
  { id: 'vibration', name: 'Vibration', unit: 'mm/s', min: 0, max: 5, normal: 0.45 },
  { id: 'pressure', name: 'Pressure', unit: 'PSI', min: 90, max: 110, normal: 101.3 },
  { id: 'rpm', name: 'RPM', unit: 'rpm', min: 1000, max: 3000, normal: 1500 }
]

export const CHART_COLORS = {
  primary: '#3b82f6',
  success: '#22c55e',
  warning: '#f59e0b',
  danger: '#ef4444',
  info: '#8b5cf6',
  gray: '#6b7280'
}

export const STORAGE_KEYS = {
  THEME: 'theme',
  ACCESS_TOKEN: 'access_token',
  USER_PREFS: 'user_preferences'
}

export const WEBSOCKET_EVENTS = {
  CONNECT: 'connect',
  DISCONNECT: 'disconnect',
  SENSOR_DATA: 'sensor_data',
  ANOMALY_ALERT: 'anomaly_alert',
  METRICS_UPDATE: 'metrics_update'
}

export const DEFAULT_SETTINGS = {
  refreshInterval: 5000,
  chartType: 'line',
  darkMode: false,
  notificationsEnabled: true,
  autoSaveReports: false
}