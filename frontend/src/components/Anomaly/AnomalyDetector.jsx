import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { AlertTriangle, CheckCircle, Activity, TrendingUp, Download, RefreshCw } from 'lucide-react'
import { anomalyAPI } from '../../services/anomalyAPI'
import toast from 'react-hot-toast'
import SensorHeatmap from './SensorHeatmap'
import AnomalyTable from './AnomalyTable'

const AnomalyDetector = () => {
  const [sensorData, setSensorData] = useState({
    temperature: 75,
    vibration: 0.45,
    pressure: 101.3,
    rpm: 1500,
    machine_id: 'M-001'
  })
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])

  const handleChange = (e) => {
    setSensorData({
      ...sensorData,
      [e.target.name]: parseFloat(e.target.value)
    })
  }

  const handleDetect = async () => {
    setLoading(true)
    try {
      const response = await anomalyAPI.detect({
        machine_id: sensorData.machine_id,
        sensor_data: {
          temperature: sensorData.temperature,
          vibration: sensorData.vibration,
          pressure: sensorData.pressure,
          rpm: sensorData.rpm
        }
      })
      
      setResult(response)
      setHistory(prev => [response, ...prev].slice(0, 20))
      toast[response.is_anomaly ? 'error' : 'success'](
        response.is_anomaly ? 'Anomaly detected!' : 'No anomaly detected'
      )
    } catch (error) {
      console.error('Detection error:', error)
      toast.error('Failed to detect anomaly')
    } finally {
      setLoading(false)
    }
  }

  const handleBatchDetect = async () => {
    toast.loading('Running batch detection...')
    // Simulate batch detection
    setTimeout(() => {
      toast.success('Batch detection completed')
    }, 2000)
  }

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6"
      >
        <div className="flex items-center gap-3 mb-6">
          <div className="p-2 bg-purple-100 dark:bg-purple-900/30 rounded-lg">
            <Activity className="text-purple-600" size={24} />
          </div>
          <div>
            <h2 className="text-xl font-bold dark:text-white">Real-time Anomaly Detection</h2>
            <p className="text-sm text-gray-500">Detect abnormal sensor patterns using Isolation Forest</p>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Input form */}
          <div>
            <label className="block text-sm font-medium mb-2 dark:text-gray-300">Machine ID</label>
            <input
              type="text"
              name="machine_id"
              value={sensorData.machine_id}
              onChange={handleChange}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-purple-500 dark:bg-gray-700 dark:text-white mb-4"
            />

            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-2">Temperature (°C)</label>
                <input
                  type="number"
                  name="temperature"
                  value={sensorData.temperature}
                  onChange={handleChange}
                  step="0.5"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">Vibration (mm/s)</label>
                <input
                  type="number"
                  name="vibration"
                  value={sensorData.vibration}
                  onChange={handleChange}
                  step="0.05"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">Pressure (PSI)</label>
                <input
                  type="number"
                  name="pressure"
                  value={sensorData.pressure}
                  onChange={handleChange}
                  step="0.5"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                />
              </div>
              <div>
                <label className="block text-sm font-medium mb-2">RPM</label>
                <input
                  type="number"
                  name="rpm"
                  value={sensorData.rpm}
                  onChange={handleChange}
                  step="10"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                />
              </div>
            </div>

            <div className="flex gap-3 mt-6">
              <button
                onClick={handleDetect}
                disabled={loading}
                className="flex-1 bg-purple-600 hover:bg-purple-700 text-white py-2 rounded-lg flex items-center justify-center gap-2"
              >
                {loading ? (
                  <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                ) : (
                  <Activity size={16} />
                )}
                Detect Anomaly
              </button>
              <button
                onClick={handleBatchDetect}
                className="px-4 bg-gray-200 dark:bg-gray-700 hover:bg-gray-300 dark:hover:bg-gray-600 rounded-lg"
              >
                <Download size={16} />
              </button>
            </div>
          </div>

          {/* Results */}
          {result && (
            <div className={`p-4 rounded-lg ${
              result.is_anomaly 
                ? 'bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800'
                : 'bg-green-50 dark:bg-green-900/20 border border-green-200 dark:border-green-800'
            }`}>
              <div className="flex items-center gap-3 mb-3">
                {result.is_anomaly ? (
                  <AlertTriangle className="text-red-500" size={24} />
                ) : (
                  <CheckCircle className="text-green-500" size={24} />
                )}
                <div>
                  <h3 className="font-semibold">
                    {result.is_anomaly ? 'Anomaly Detected!' : 'Normal Operation'}
                  </h3>
                  <p className="text-sm">Anomaly Score: {(result.anomaly_score * 100).toFixed(1)}%</p>
                </div>
              </div>
              
              <div className="space-y-2">
                <p className="text-sm">
                  <strong>Severity:</strong> {result.severity}
                </p>
                <p className="text-sm">
                  <strong>Affected Sensors:</strong> {result.affected_sensors?.join(', ') || 'None'}
                </p>
                <p className="text-sm">
                  <strong>Alert:</strong> {result.alert_message}
                </p>
                <div className="mt-3 p-2 bg-white/50 dark:bg-gray-800/50 rounded">
                  <p className="text-sm font-medium">Recommended Action</p>
                  <p className="text-sm">{result.recommended_action}</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </motion.div>

      {/* Sensor Heatmap */}
      <SensorHeatmap data={history} />

      {/* Anomaly History Table */}
      <AnomalyTable anomalies={history} />
    </div>
  )
}

export default AnomalyDetector