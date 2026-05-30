import React, { useEffect, useRef } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { Thermometer, Activity, Gauge, Zap, TrendingUp, TrendingDown } from 'lucide-react'

const LiveSensorFeed = ({ readings }) => {
  const containerRef = useRef(null)

  useEffect(() => {
    if (containerRef.current) {
      containerRef.current.scrollTop = containerRef.current.scrollHeight
    }
  }, [readings])

  const getSensorIcon = (name) => {
    switch(name) {
      case 'temperature': return <Thermometer size={14} />
      case 'vibration': return <Activity size={14} />
      case 'pressure': return <Gauge size={14} />
      case 'rpm': return <Zap size={14} />
      default: return <Activity size={14} />
    }
  }

  const getTrendIcon = (current, previous) => {
    if (!previous) return null
    if (current > previous) return <TrendingUp size={12} className="text-red-500" />
    if (current < previous) return <TrendingDown size={12} className="text-green-500" />
    return null
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 overflow-hidden">
      <div className="p-4 border-b border-gray-200 dark:border-gray-700">
        <h3 className="font-semibold dark:text-white">Live Sensor Feed</h3>
        <p className="text-xs text-gray-500">Real-time sensor readings from simulation</p>
      </div>

      <div ref={containerRef} className="h-96 overflow-y-auto">
        <AnimatePresence>
          {readings.map((reading, idx) => {
            const prevReading = readings[idx + 1]
            return (
              <motion.div
                key={idx}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                exit={{ opacity: 0, x: 20 }}
                className="p-3 border-b border-gray-100 dark:border-gray-700 hover:bg-gray-50 dark:hover:bg-gray-700/50"
              >
                <div className="flex justify-between items-start mb-2">
                  <div>
                    <span className="text-xs font-mono text-gray-500">
                      {new Date(reading.timestamp).toLocaleTimeString()}
                    </span>
                    <span className="ml-2 text-xs bg-gray-100 dark:bg-gray-700 px-2 py-0.5 rounded">
                      Cycle {reading.cycle}
                    </span>
                  </div>
                  <div className={`px-2 py-0.5 rounded text-xs ${
                    reading.health_score > 80 ? 'bg-green-100 text-green-800 dark:bg-green-900/30 dark:text-green-300' :
                    reading.health_score > 60 ? 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900/30 dark:text-yellow-300' :
                    'bg-red-100 text-red-800 dark:bg-red-900/30 dark:text-red-300'
                  }`}>
                    Health: {reading.health_score}%
                  </div>
                </div>

                <div className="grid grid-cols-4 gap-2 text-sm">
                  {['temperature', 'vibration', 'pressure', 'rpm'].map(sensor => (
                    <div key={sensor} className="flex items-center gap-1">
                      {getSensorIcon(sensor)}
                      <span className="text-gray-500">{sensor.slice(0, 3)}:</span>
                      <span className="font-medium">{reading[sensor]}</span>
                      {getTrendIcon(reading[sensor], prevReading?.[sensor])}
                    </div>
                  ))}
                </div>
              </motion.div>
            )
          })}
        </AnimatePresence>
        
        {readings.length === 0 && (
          <div className="flex items-center justify-center h-full text-gray-500">
            <p>No data yet. Start simulation to see live feed.</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default LiveSensorFeed