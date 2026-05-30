import React from 'react'
import { motion } from 'framer-motion'

const RULGauge = ({ rul, machineId }) => {
  const maxRUL = 200
  const percentage = (rul / maxRUL) * 100
  const angle = (percentage / 100) * 180

  const getColor = () => {
    if (rul < 50) return '#ef4444'
    if (rul < 100) return '#f59e0b'
    return '#10b981'
  }

  const getStatus = () => {
    if (rul < 50) return 'Critical'
    if (rul < 100) return 'Warning'
    return 'Healthy'
  }

  return (
    <motion.div
      initial={{ scale: 0.9, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
    >
      <h3 className="font-semibold dark:text-white mb-4">Remaining Useful Life</h3>
      
      <div className="relative flex justify-center">
        <svg width="200" height="120" viewBox="0 0 200 120">
          {/* Background arc */}
          <path
            d="M 20 100 A 80 80 0 0 1 180 100"
            fill="none"
            stroke="#e5e7eb"
            strokeWidth="15"
            strokeLinecap="round"
          />
          {/* Foreground arc */}
          <motion.path
            initial={{ strokeDashoffset: 251.2 }}
            animate={{ strokeDashoffset: 251.2 * (1 - percentage / 100) }}
            transition={{ duration: 1, ease: "easeOut" }}
            d="M 20 100 A 80 80 0 0 1 180 100"
            fill="none"
            stroke={getColor()}
            strokeWidth="15"
            strokeLinecap="round"
            strokeDasharray="251.2"
            strokeDashoffset={251.2 * (1 - percentage / 100)}
          />
          {/* Needle */}
          <motion.line
            initial={{ rotate: -90 }}
            animate={{ rotate: -90 + angle }}
            transition={{ duration: 0.5, ease: "easeOut" }}
            x1="100"
            y1="100"
            x2="100"
            y2="35"
            stroke="#374151"
            strokeWidth="3"
            strokeLinecap="round"
            transform="rotate(-90 100 100)"
          />
          <circle cx="100" cy="100" r="8" fill="#374151" />
        </svg>
      </div>

      <div className="text-center mt-4">
        <p className="text-3xl font-bold dark:text-white">
          {rul.toFixed(0)} <span className="text-sm">hours</span>
        </p>
        <p className={`text-sm mt-1 ${
          getStatus() === 'Critical' ? 'text-red-500' :
          getStatus() === 'Warning' ? 'text-yellow-500' : 'text-green-500'
        }`}>
          Status: {getStatus()}
        </p>
        {machineId && (
          <p className="text-xs text-gray-500 mt-2">Machine: {machineId}</p>
        )}
      </div>
    </motion.div>
  )
}

export default RULGauge