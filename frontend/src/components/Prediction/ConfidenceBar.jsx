import React from 'react'
import { motion } from 'framer-motion'

const ConfidenceBar = ({ probability, showLabel = true }) => {
  const percentage = probability * 100
  
  const getConfidenceLevel = () => {
    if (probability > 0.7) return 'High Confidence (Risk Confirmed)'
    if (probability > 0.4) return 'Medium Confidence (Monitoring Required)'
    return 'Low Confidence (Normal Operation)'
  }

  const getColor = () => {
    if (probability > 0.7) return 'bg-red-500'
    if (probability > 0.4) return 'bg-yellow-500'
    return 'bg-green-500'
  }

  return (
    <div className="w-full">
      {showLabel && (
        <div className="flex justify-between mb-1">
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">
            Failure Probability
          </span>
          <span className="text-xs font-medium text-gray-500 dark:text-gray-400">
            {percentage.toFixed(1)}%
          </span>
        </div>
      )}
      <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
        <motion.div
          initial={{ width: 0 }}
          animate={{ width: `${percentage}%` }}
          transition={{ duration: 0.8, ease: "easeOut" }}
          className={`h-2.5 rounded-full ${getColor()}`}
        />
      </div>
      {showLabel && (
        <p className="text-xs text-gray-500 mt-1">{getConfidenceLevel()}</p>
      )}
    </div>
  )
}

export default ConfidenceBar