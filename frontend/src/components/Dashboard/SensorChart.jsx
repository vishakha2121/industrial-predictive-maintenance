import React, { useState } from 'react'
import {
  LineChart,
  Line,
  Area,
  AreaChart,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  Brush
} from 'recharts'
import { motion } from 'framer-motion'

const SensorChart = ({ data, title, sensorType }) => {
  const [chartType, setChartType] = useState('line')
  const [timeRange, setTimeRange] = useState('24h')

  const colors = {
    temperature: '#ef4444',
    vibration: '#f59e0b',
    pressure: '#3b82f6',
    rpm: '#10b981',
  }

  const CustomTooltip = ({ active, payload, label }) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-white dark:bg-gray-800 p-3 rounded-lg shadow-lg border border-gray-200 dark:border-gray-700">
          <p className="text-sm font-semibold dark:text-white">{label}</p>
          {payload.map((entry, index) => (
            <p key={index} className="text-sm" style={{ color: entry.color }}>
              {entry.name}: {entry.value.toFixed(2)}
            </p>
          ))}
        </div>
      )
    }
    return null
  }

  const ChartComponent = chartType === 'line' ? LineChart : AreaChart
  const DataComponent = chartType === 'line' ? Line : Area

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
    >
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-4 gap-3">
        <div>
          <h3 className="text-lg font-semibold dark:text-white">{title}</h3>
          <p className="text-sm text-gray-500">Real-time sensor monitoring</p>
        </div>
        <div className="flex gap-2">
          <select
            value={chartType}
            onChange={(e) => setChartType(e.target.value)}
            className="px-3 py-1 border border-gray-300 dark:border-gray-600 rounded-lg text-sm dark:bg-gray-700 dark:text-white"
          >
            <option value="line">Line Chart</option>
            <option value="area">Area Chart</option>
          </select>
          <select
            value={timeRange}
            onChange={(e) => setTimeRange(e.target.value)}
            className="px-3 py-1 border border-gray-300 dark:border-gray-600 rounded-lg text-sm dark:bg-gray-700 dark:text-white"
          >
            <option value="1h">Last Hour</option>
            <option value="6h">Last 6 Hours</option>
            <option value="24h">Last 24 Hours</option>
            <option value="7d">Last 7 Days</option>
          </select>
        </div>
      </div>

      <ResponsiveContainer width="100%" height={400}>
        <ChartComponent data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="#374151" opacity={0.1} />
          <XAxis 
            dataKey="timestamp" 
            stroke="#6b7280"
            tick={{ fill: '#6b7280', fontSize: 12 }}
          />
          <YAxis stroke="#6b7280" tick={{ fill: '#6b7280', fontSize: 12 }} />
          <Tooltip content={<CustomTooltip />} />
          <Legend />
          <Brush 
            dataKey="timestamp" 
            height={30} 
            stroke="#3b82f6"
            tickFormatter={(value) => value.split(' ')[0]}
          />
          <DataComponent
            type="monotone"
            dataKey="temperature"
            stroke={colors.temperature}
            fill={colors.temperature}
            fillOpacity={0.1}
            name="Temperature (°C)"
          />
          <DataComponent
            type="monotone"
            dataKey="vibration"
            stroke={colors.vibration}
            fill={colors.vibration}
            fillOpacity={0.1}
            name="Vibration (mm/s)"
          />
          <DataComponent
            type="monotone"
            dataKey="pressure"
            stroke={colors.pressure}
            fill={colors.pressure}
            fillOpacity={0.1}
            name="Pressure (PSI)"
          />
          <DataComponent
            type="monotone"
            dataKey="rpm"
            stroke={colors.rpm}
            fill={colors.rpm}
            fillOpacity={0.1}
            name="RPM"
          />
        </ChartComponent>
      </ResponsiveContainer>
    </motion.div>
  )
}

export default SensorChart