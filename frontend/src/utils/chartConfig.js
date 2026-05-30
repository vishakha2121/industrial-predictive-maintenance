export const chartColors = {
  temperature: '#ef4444',
  vibration: '#f59e0b',
  pressure: '#3b82f6',
  rpm: '#10b981',
  anomaly: '#8b5cf6'
}

export const chartGradients = {
  temperature: 'url(#temperatureGradient)',
  vibration: 'url(#vibrationGradient)',
  pressure: 'url(#pressureGradient)',
  rpm: 'url(#rpmGradient)'
}

export const chartDefaults = {
  margin: { top: 10, right: 30, left: 0, bottom: 0 },
  animationDuration: 500,
  animationEasing: 'ease-out'
}

export const tooltipStyle = {
  contentStyle: {
    backgroundColor: 'rgba(0, 0, 0, 0.8)',
    border: 'none',
    borderRadius: '8px',
    color: '#fff',
    fontSize: '12px',
    padding: '8px 12px'
  }
}

export const getSensorConfig = (sensorType) => {
  const configs = {
    temperature: {
      label: 'Temperature',
      unit: '°C',
      color: '#ef4444',
      min: 60,
      max: 120,
      ideal: [70, 80]
    },
    vibration: {
      label: 'Vibration',
      unit: 'mm/s',
      color: '#f59e0b',
      min: 0,
      max: 5,
      ideal: [0, 0.5]
    },
    pressure: {
      label: 'Pressure',
      unit: 'PSI',
      color: '#3b82f6',
      min: 90,
      max: 110,
      ideal: [100, 102]
    },
    rpm: {
      label: 'RPM',
      unit: 'rpm',
      color: '#10b981',
      min: 1000,
      max: 3000,
      ideal: [1400, 1600]
    }
  }
  return configs[sensorType] || configs.temperature
}

export const generateChartData = (rawData, sensors) => {
  if (!rawData || !rawData.timestamps) return []
  return rawData.timestamps.map((timestamp, idx) => {
    const point = { timestamp }
    sensors.forEach(sensor => {
      point[sensor] = rawData.sensors[sensor]?.[idx] || 0
    })
    return point
  })
}