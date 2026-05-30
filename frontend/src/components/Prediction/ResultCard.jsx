import React from 'react'
import { motion } from 'framer-motion'
import { AlertTriangle, CheckCircle, TrendingUp, TrendingDown, Clock, FileText } from 'lucide-react'

const ResultCard = ({ result }) => {
  if (!result) return null

  const getRiskIcon = () => {
    if (result.risk_level === 'HIGH') return <AlertTriangle className="text-red-500" size={24} />
    if (result.risk_level === 'MEDIUM') return <TrendingUp className="text-yellow-500" size={24} />
    return <CheckCircle className="text-green-500" size={24} />
  }

  const getRiskColor = () => {
    if (result.risk_level === 'HIGH') return 'border-red-500 bg-red-50 dark:bg-red-900/20'
    if (result.risk_level === 'MEDIUM') return 'border-yellow-500 bg-yellow-50 dark:bg-yellow-900/20'
    return 'border-green-500 bg-green-50 dark:bg-green-900/20'
  }

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className={`border-l-4 rounded-lg p-5 ${getRiskColor()}`}
    >
      <div className="flex items-start gap-4">
        {getRiskIcon()}
        <div className="flex-1">
          <h3 className="font-semibold dark:text-white">Prediction Result</h3>
          <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
            Machine: {result.machine_id} | Time: {new Date(result.timestamp).toLocaleString()}
          </p>
          
          <div className="mt-4 grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <p className="text-sm text-gray-500">Failure Probability</p>
              <p className="text-2xl font-bold">{(result.failure_probability * 100).toFixed(1)}%</p>
            </div>
            <div>
              <p className="text-sm text-gray-500">Risk Level</p>
              <p className={`font-semibold ${
                result.risk_level === 'HIGH' ? 'text-red-600' :
                result.risk_level === 'MEDIUM' ? 'text-yellow-600' : 'text-green-600'
              }`}>
                {result.risk_level}
              </p>
            </div>
          </div>

          <div className="mt-4 p-3 bg-white/50 dark:bg-gray-800/50 rounded-lg">
            <p className="text-sm font-medium mb-1">Recommendation</p>
            <p className="text-sm">{result.recommendation}</p>
          </div>

          {result.contributing_factors && result.contributing_factors.length > 0 && (
            <div className="mt-3">
              <p className="text-xs text-gray-500">Contributing factors:</p>
              <div className="flex flex-wrap gap-2 mt-1">
                {result.contributing_factors.map((factor, i) => (
                  <span key={i} className="text-xs bg-gray-200 dark:bg-gray-700 px-2 py-1 rounded">
                    {factor}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </motion.div>
  )
}

export default ResultCard