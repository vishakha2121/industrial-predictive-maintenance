import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { Clock, TrendingUp, Calendar, AlertTriangle, Download, RefreshCw } from 'lucide-react'
import { rulAPI } from '../../services/rulAPI'
import toast from 'react-hot-toast'
import RULTimeline from './RULTimeline'
import MaintenanceAlert from './MaintenanceAlert'

const RULEstimator = () => {
  const [machineId, setMachineId] = useState('M-001')
  const [currentCycle, setCurrentCycle] = useState(100)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleEstimate = async () => {
    setLoading(true)
    try {
      // Generate mock historical data
      const history = Array.from({ length: 20 }, (_, i) => ({
        temperature: 75 + Math.random() * 10,
        vibration: 0.4 + Math.random() * 0.3,
        pressure: 101.3 + Math.random() * 2,
        rpm: 1500 + Math.random() * 100
      }))

      const response = await rulAPI.estimate({
        machine_id: machineId,
        current_cycle: currentCycle,
        sensor_history: history
      })
      
      setResult(response)
      toast.success('RUL estimation completed')
    } catch (error) {
      console.error('RUL estimation error:', error)
      toast.error('Failed to estimate RUL')
    } finally {
      setLoading(false)
    }
  }

  const getUrgencyColor = (urgency) => {
    switch(urgency) {
      case 'CRITICAL': return 'text-red-600 bg-red-100 dark:bg-red-900/30'
      case 'HIGH': return 'text-orange-600 bg-orange-100 dark:bg-orange-900/30'
      case 'MEDIUM': return 'text-yellow-600 bg-yellow-100 dark:bg-yellow-900/30'
      default: return 'text-green-600 bg-green-100 dark:bg-green-900/30'
    }
  }

  return (
    <div className="space-y-6">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6"
      >
        <div className="flex items-center gap-3 mb-6">
          <div className="p-2 bg-cyan-100 dark:bg-cyan-900/30 rounded-lg">
            <Clock className="text-cyan-600" size={24} />
          </div>
          <div>
            <h2 className="text-xl font-bold dark:text-white">Remaining Useful Life (RUL) Estimator</h2>
            <p className="text-sm text-gray-500">Predict remaining operational hours before failure</p>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <label className="block text-sm font-medium mb-2 dark:text-gray-300">Machine ID</label>
            <input
              type="text"
              value={machineId}
              onChange={(e) => setMachineId(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-cyan-500 dark:bg-gray-700 dark:text-white mb-4"
            />

            <label className="block text-sm font-medium mb-2 dark:text-gray-300">Current Cycle</label>
            <input
              type="number"
              value={currentCycle}
              onChange={(e) => setCurrentCycle(parseInt(e.target.value))}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-cyan-500 dark:bg-gray-700 dark:text-white"
            />

            <button
              onClick={handleEstimate}
              disabled={loading}
              className="w-full mt-6 bg-cyan-600 hover:bg-cyan-700 text-white py-2 rounded-lg flex items-center justify-center gap-2"
            >
              {loading ? (
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
              ) : (
                <TrendingUp size={16} />
              )}
              Estimate RUL
            </button>
          </div>

          {result && (
            <div className="bg-gradient-to-br from-cyan-50 to-blue-50 dark:from-cyan-900/20 dark:to-blue-900/20 rounded-lg p-5">
              <div className="text-center mb-4">
                <p className="text-sm text-gray-500">Estimated Remaining Useful Life</p>
                <p className="text-4xl font-bold text-cyan-600 dark:text-cyan-400">
                  {result.estimated_rul.toFixed(0)}
                </p>
                <p className="text-sm text-gray-500">hours</p>
              </div>

              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-sm">Confidence Interval:</span>
                  <span className="text-sm font-medium">
                    {result.confidence_lower.toFixed(0)} - {result.confidence_upper.toFixed(0)} hrs
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-sm">Maintenance Urgency:</span>
                  <span className={`text-sm font-medium px-2 py-0.5 rounded ${getUrgencyColor(result.maintenance_urgency)}`}>
                    {result.maintenance_urgency}
                  </span>
                </div>
                <div className="pt-3 border-t border-gray-200 dark:border-gray-700">
                  <p className="text-sm font-medium mb-1">Recommended Action:</p>
                  <p className="text-sm">{result.recommended_action}</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </motion.div>

      {/* RUL Timeline Chart */}
      {result && <RULTimeline rul={result.estimated_rul} />}
      
      {/* Maintenance Alert */}
      {result && result.maintenance_urgency !== 'LOW' && (
        <MaintenanceAlert urgency={result.maintenance_urgency} action={result.recommended_action} />
      )}
    </div>
  )
}

export default RULEstimator