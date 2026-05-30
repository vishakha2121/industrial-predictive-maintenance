import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { Activity, Thermometer, Gauge, TrendingUp, Zap, Play, Upload } from 'lucide-react'
import { predictionAPI } from '../../services/predictionAPI'
import toast from 'react-hot-toast'

const FailurePredictor = ({ onPredictionComplete }) => {
  const [formData, setFormData] = useState({
    temperature: 75,
    vibration: 0.45,
    pressure: 101.3,
    rpm: 1500,
    machine_id: 'M-001'
  })
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: parseFloat(e.target.value)
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    
    try {
      const response = await predictionAPI.predict({
        machine_id: formData.machine_id,
        sensor_data: {
          temperature: formData.temperature,
          vibration: formData.vibration,
          pressure: formData.pressure,
          rpm: formData.rpm
        }
      })
      
      setResult(response)
      toast.success('Prediction completed successfully!')
      if (onPredictionComplete) onPredictionComplete(response)
    } catch (error) {
      console.error('Prediction error:', error)
      toast.error('Failed to get prediction. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleReset = () => {
    setFormData({
      temperature: 75,
      vibration: 0.45,
      pressure: 101.3,
      rpm: 1500,
      machine_id: 'M-001'
    })
    setResult(null)
  }

  const sensors = [
    { name: 'temperature', label: 'Temperature (°C)', icon: Thermometer, min: 60, max: 120, step: 0.5, normal: 75 },
    { name: 'vibration', label: 'Vibration (mm/s)', icon: Activity, min: 0.1, max: 5.0, step: 0.05, normal: 0.45 },
    { name: 'pressure', label: 'Pressure (PSI)', icon: Gauge, min: 90, max: 110, step: 0.5, normal: 101.3 },
    { name: 'rpm', label: 'RPM', icon: Zap, min: 1000, max: 3000, step: 10, normal: 1500 },
  ]

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6"
    >
      <div className="flex items-center gap-3 mb-6">
        <div className="p-2 bg-primary-100 dark:bg-primary-900/30 rounded-lg">
          <TrendingUp className="text-primary-600" size={24} />
        </div>
        <div>
          <h2 className="text-xl font-bold dark:text-white">Failure Prediction</h2>
          <p className="text-sm text-gray-500">Enter sensor readings to predict failure probability</p>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Machine ID */}
        <div>
          <label className="block text-sm font-medium mb-2 dark:text-gray-300">Machine ID</label>
          <input
            type="text"
            name="machine_id"
            value={formData.machine_id}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-primary-500 dark:bg-gray-700 dark:text-white"
            required
          />
        </div>

        {/* Sensor inputs */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {sensors.map((sensor) => (
            <div key={sensor.name}>
              <label className="flex items-center gap-2 text-sm font-medium mb-2 dark:text-gray-300">
                <sensor.icon size={16} />
                {sensor.label}
              </label>
              <div className="flex items-center gap-3">
                <input
                  type="range"
                  name={sensor.name}
                  min={sensor.min}
                  max={sensor.max}
                  step={sensor.step}
                  value={formData[sensor.name]}
                  onChange={handleChange}
                  className="flex-1"
                />
                <input
                  type="number"
                  name={sensor.name}
                  value={formData[sensor.name]}
                  onChange={handleChange}
                  step={sensor.step}
                  className="w-24 px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
                />
              </div>
              <div className="flex justify-between mt-1">
                <span className="text-xs text-gray-500">Min: {sensor.min}</span>
                <span className="text-xs text-gray-500">Normal: {sensor.normal}</span>
                <span className="text-xs text-gray-500">Max: {sensor.max}</span>
              </div>
            </div>
          ))}
        </div>

        {/* Action buttons */}
        <div className="flex gap-3">
          <button
            type="submit"
            disabled={loading}
            className="flex-1 btn-primary flex items-center justify-center gap-2"
          >
            {loading ? (
              <>
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                Predicting...
              </>
            ) : (
              <>
                <Play size={16} />
                Predict Failure
              </>
            )}
          </button>
          <button
            type="button"
            onClick={handleReset}
            className="px-6 btn-secondary"
          >
            Reset
          </button>
        </div>
      </form>

      {/* Results section */}
      {result && (
        <motion.div
          initial={{ opacity: 0, height: 0 }}
          animate={{ opacity: 1, height: 'auto' }}
          className="mt-6 pt-6 border-t border-gray-200 dark:border-gray-700"
        >
          <h3 className="font-semibold mb-3 dark:text-white">Prediction Result</h3>
          <div className={`p-4 rounded-lg ${
            result.risk_level === 'HIGH' ? 'bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800' :
            result.risk_level === 'MEDIUM' ? 'bg-yellow-50 dark:bg-yellow-900/20 border border-yellow-200 dark:border-yellow-800' :
            'bg-green-50 dark:bg-green-900/20 border border-green-200 dark:border-green-800'
          }`}>
            <div className="flex justify-between items-center mb-2">
              <span className="font-medium">Failure Probability</span>
              <span className="text-2xl font-bold">
                {(result.failure_probability * 100).toFixed(1)}%
              </span>
            </div>
            <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2 mb-3">
              <div 
                className={`h-2 rounded-full ${
                  result.risk_level === 'HIGH' ? 'bg-red-500' :
                  result.risk_level === 'MEDIUM' ? 'bg-yellow-500' : 'bg-green-500'
                }`}
                style={{ width: `${result.failure_probability * 100}%` }}
              />
            </div>
            <p className="text-sm mb-2">
              <strong>Risk Level:</strong> {result.risk_level}
            </p>
            <p className="text-sm">{result.recommendation}</p>
          </div>
        </motion.div>
      )}
    </motion.div>
  )
}

export default FailurePredictor