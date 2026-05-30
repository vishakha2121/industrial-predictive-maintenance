import React from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { AlertTriangle, X, Bell, Clock } from 'lucide-react'
import toast from 'react-hot-toast'

const AnomalyAlert = ({ anomalies, onDismiss }) => {
  const getSeverityColor = (severity) => {
    switch(severity) {
      case 'CRITICAL': return 'bg-red-100 dark:bg-red-900/30 border-red-500 text-red-800 dark:text-red-200'
      case 'HIGH': return 'bg-orange-100 dark:bg-orange-900/30 border-orange-500 text-orange-800 dark:text-orange-200'
      case 'MEDIUM': return 'bg-yellow-100 dark:bg-yellow-900/30 border-yellow-500 text-yellow-800 dark:text-yellow-200'
      default: return 'bg-blue-100 dark:bg-blue-900/30 border-blue-500 text-blue-800 dark:text-blue-200'
    }
  }

  const getSeverityIcon = (severity) => {
    if (severity === 'CRITICAL' || severity === 'HIGH') return <AlertTriangle size={18} />
    return <Bell size={18} />
  }

  const handleAcknowledge = (id) => {
    toast.success('Anomaly acknowledged')
    if (onDismiss) onDismiss(id)
  }

  if (!anomalies || anomalies.length === 0) {
    return null
  }

  return (
    <div className="space-y-3">
      <div className="flex items-center gap-2 mb-3">
        <AlertTriangle className="text-red-500" size={20} />
        <h3 className="font-semibold dark:text-white">Recent Anomalies Detected</h3>
        <span className="bg-red-100 dark:bg-red-900 text-red-800 dark:text-red-200 text-xs px-2 py-1 rounded-full">
          {anomalies.length} active
        </span>
      </div>

      <AnimatePresence>
        {anomalies.map((anomaly) => (
          <motion.div
            key={anomaly.id}
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: 20 }}
            className={`border-l-4 rounded-lg p-4 ${getSeverityColor(anomaly.severity)}`}
          >
            <div className="flex items-start justify-between">
              <div className="flex gap-3">
                {getSeverityIcon(anomaly.severity)}
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <span className="font-medium">{anomaly.machine_id}</span>
                    <span className="text-xs px-2 py-0.5 rounded-full bg-black/10 dark:bg-white/10">
                      {anomaly.severity}
                    </span>
                  </div>
                  <p className="text-sm">{anomaly.message}</p>
                  <div className="flex items-center gap-2 mt-2">
                    <Clock size={12} />
                    <span className="text-xs">{anomaly.timestamp}</span>
                    <span className="text-xs text-gray-600 dark:text-gray-400">
                      Score: {(anomaly.score * 100).toFixed(1)}%
                    </span>
                  </div>
                </div>
              </div>
              <button
                onClick={() => handleAcknowledge(anomaly.id)}
                className="p-1 hover:bg-black/10 rounded-lg transition-colors"
              >
                <X size={14} />
              </button>
            </div>
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  )
}

export default AnomalyAlert