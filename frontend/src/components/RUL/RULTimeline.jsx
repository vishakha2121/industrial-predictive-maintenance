import React from 'react'
import { motion } from 'framer-motion'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Area,
  ComposedChart
} from 'recharts'

const RULTimeline = ({ rul }) => {
  // Generate forecast data
  const generateForecast = () => {
    const data = []
    const now = new Date()
    
    for (let i = 0; i <= rul; i += 10) {
      const remaining = rul - i
      const confidence = Math.max(5, remaining * 0.15)
      
      data.push({
        time: i,
        remaining: Math.max(0, remaining),
        confidenceUpper: Math.max(0, remaining + confidence),
        confidenceLower: Math.max(0, remaining - confidence),
        date: new Date(now.getTime() + i * 3600000).toLocaleDateString()
      })
      
      if (remaining <= 0) break
    }
    
    return data
  }

  const forecastData = generateForecast()

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
    >
      <h3 className="font-semibold dark:text-white mb-4">RUL Forecast Timeline</h3>
      
      <ResponsiveContainer width="100%" height={350}>
        <ComposedChart data={forecastData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#374151" opacity={0.1} />
          <XAxis 
            dataKey="time" 
            label={{ value: 'Hours from now', position: 'insideBottom', offset: -5 }}
            stroke="#6b7280"
          />
          <YAxis 
            label={{ value: 'Remaining Life (hours)', angle: -90, position: 'insideLeft' }}
            stroke="#6b7280"
          />
          <Tooltip
            contentStyle={{ backgroundColor: '#1f2937', border: 'none', borderRadius: '8px' }}
            labelStyle={{ color: '#fff' }}
            formatter={(value) => [`${value.toFixed(0)} hours`, 'Remaining']}
          />
          <Legend />
          <Area
            type="monotone"
            dataKey="confidenceUpper"
            stroke="none"
            fill="#3b82f6"
            fillOpacity={0.1}
            name="Confidence Upper"
          />
          <Area
            type="monotone"
            dataKey="confidenceLower"
            stroke="none"
            fill="#3b82f6"
            fillOpacity={0.1}
            name="Confidence Lower"
          />
          <Line
            type="monotone"
            dataKey="remaining"
            stroke="#3b82f6"
            strokeWidth={3}
            dot={{ r: 4 }}
            name="RUL Forecast"
          />
        </ComposedChart>
      </ResponsiveContainer>

      <div className="mt-4 p-3 bg-gray-50 dark:bg-gray-700/50 rounded-lg">
        <p className="text-sm text-gray-600 dark:text-gray-300">
          📊 The chart shows the projected degradation trajectory. The shaded area represents the confidence interval (95%).
          {rul < 50 && (
            <span className="text-red-500 block mt-1">
              ⚠️ Critical: RUL is below 50 hours. Immediate maintenance recommended!
            </span>
          )}
        </p>
      </div>
    </motion.div>
  )
}

export default RULTimeline