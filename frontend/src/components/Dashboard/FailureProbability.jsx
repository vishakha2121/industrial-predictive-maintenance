import React from 'react'
import { motion } from 'framer-motion'
import { AlertTriangle, CheckCircle } from 'lucide-react'

const FailureProbability = ({ probability, machineId }) => {
  const getColor = () => {
    if (probability > 0.7) return 'bg-red-500'
    if (probability > 0.4) return 'bg-yellow-500'
    return 'bg-green-500'
  }

  const getMessage = () => {
    if (probability > 0.7) return 'High risk - Immediate action required!'
    if (probability > 0.4) return 'Medium risk - Schedule maintenance soon'
    return 'Low risk - Normal operation'
  }

  return (
    <motion.div
      initial={{ scale: 0.9, opacity: 0 }}
      animate={{ scale: 1, opacity: 1 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
    >
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold dark:text-white">Failure Probability</h3>
        {probability > 0.4 ? (
          <AlertTriangle className="text-yellow-500" size={20} />
        ) : (
          <CheckCircle className="text-green-500" size={20} />
        )}
      </div>

      <div className="relative pt-1">
        <div className="flex mb-2 items-center justify-between">
          <div>
            <span className="text-xs font-semibold inline-block text-gray-600 dark:text-gray-400">
              Risk Level
            </span>
          </div>
          <div className="text-right">
            <span className="text-xs font-semibold inline-block text-gray-600 dark:text-gray-400">
              {(probability * 100).toFixed(1)}%
            </span>
          </div>
        </div>
        <div className="overflow-hidden h-3 text-xs flex rounded-full bg-gray-200 dark:bg-gray-700">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${probability * 100}%` }}
            transition={{ duration: 0.8, ease: "easeOut" }}
            className={`shadow-none flex flex-col text-center whitespace-nowrap text-white justify-center ${getColor()}`}
          />
        </div>
      </div>

      <div className="mt-4 p-3 bg-gray-50 dark:bg-gray-700/50 rounded-lg">
        <p className="text-sm dark:text-gray-300">{getMessage()}</p>
        {machineId && (
          <p className="text-xs text-gray-500 mt-2">Machine: {machineId}</p>
        )}
      </div>

      <div className="mt-3 flex justify-between text-xs text-gray-500">
        <span>Low Risk</span>
        <span>Medium Risk</span>
        <span>High Risk</span>
      </div>
    </motion.div>
  )
}

export default FailureProbability