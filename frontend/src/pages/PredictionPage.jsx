import React, { useState } from 'react'
import { motion } from 'framer-motion'
import FailurePredictor from '../components/Prediction/FailurePredictor'
import ResultCard from '../components/Prediction/ResultCard'
import ConfidenceBar from '../components/Prediction/ConfidenceBar'
import { History, TrendingUp, BarChart3 } from 'lucide-react'

const PredictionPage = () => {
  const [predictions, setPredictions] = useState([])

  const handlePredictionComplete = (result) => {
    setPredictions(prev => [result, ...prev].slice(0, 10))
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold dark:text-white">Failure Prediction</h1>
        <p className="text-gray-500">Predict machine failures before they occur using AI models</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <FailurePredictor onPredictionComplete={handlePredictionComplete} />
        </div>
        <div className="space-y-6">
          <div className="bg-gradient-to-br from-primary-50 to-primary-100 dark:from-primary-900/20 dark:to-primary-800/20 rounded-xl p-5">
            <div className="flex items-center gap-2 mb-3">
              <TrendingUp className="text-primary-600" size={20} />
              <h3 className="font-semibold">Model Information</h3>
            </div>
            <p className="text-sm text-gray-600 dark:text-gray-300">
              Using XGBoost classifier trained on historical sensor data with 94% accuracy.
              The model considers temperature, vibration, pressure, and RPM patterns.
            </p>
          </div>
          
          <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5">
            <div className="flex items-center gap-2 mb-3">
              <History size={18} />
              <h3 className="font-semibold">Recent Predictions</h3>
            </div>
            {predictions.length > 0 ? (
              <div className="space-y-3">
                {predictions.map((pred, idx) => (
                  <div key={idx} className="text-sm">
                    <div className="flex justify-between">
                      <span className="text-gray-500">{new Date(pred.timestamp).toLocaleTimeString()}</span>
                      <span className={pred.risk_level === 'HIGH' ? 'text-red-500' : pred.risk_level === 'MEDIUM' ? 'text-yellow-500' : 'text-green-500'}>
                        {(pred.failure_probability * 100).toFixed(0)}%
                      </span>
                    </div>
                    <ConfidenceBar probability={pred.failure_probability} showLabel={false} />
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-sm text-gray-500">No predictions yet</p>
            )}
          </div>
        </div>
      </div>

      {predictions.length > 0 && (
        <div>
          <h2 className="text-lg font-semibold mb-3">Latest Prediction Result</h2>
          <ResultCard result={predictions[0]} />
        </div>
      )}
    </div>
  )
}

export default PredictionPage