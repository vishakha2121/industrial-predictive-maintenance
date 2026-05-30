import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { Check, ChevronDown, Thermometer, Activity, Gauge, Zap } from 'lucide-react'

const SensorSelector = ({ onSelect, selectedSensors }) => {
  const [isOpen, setIsOpen] = useState(false)

  const sensors = [
    { id: 'temperature', name: 'Temperature', icon: Thermometer, unit: '°C', color: 'red' },
    { id: 'vibration', name: 'Vibration', icon: Activity, unit: 'mm/s', color: 'orange' },
    { id: 'pressure', name: 'Pressure', icon: Gauge, unit: 'PSI', color: 'blue' },
    { id: 'rpm', name: 'RPM', icon: Zap, unit: 'rpm', color: 'green' },
  ]

  const toggleSensor = (sensorId) => {
    const newSelection = selectedSensors.includes(sensorId)
      ? selectedSensors.filter(id => id !== sensorId)
      : [...selectedSensors, sensorId]
    onSelect(newSelection)
  }

  const selectAll = () => {
    onSelect(sensors.map(s => s.id))
  }

  const clearAll = () => {
    onSelect([])
  }

  return (
    <div className="relative">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="w-full flex items-center justify-between px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg bg-white dark:bg-gray-700 text-gray-700 dark:text-gray-200"
      >
        <span>Select Sensors ({selectedSensors.length})</span>
        <ChevronDown size={16} className={`transform transition-transform ${isOpen ? 'rotate-180' : ''}`} />
      </button>

      {isOpen && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className="absolute top-full left-0 right-0 mt-1 bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg shadow-lg z-10"
        >
          <div className="p-2 border-b border-gray-200 dark:border-gray-700 flex gap-2">
            <button onClick={selectAll} className="text-xs px-2 py-1 bg-primary-100 dark:bg-primary-900/30 text-primary-700 rounded">
              Select All
            </button>
            <button onClick={clearAll} className="text-xs px-2 py-1 bg-gray-100 dark:bg-gray-700 rounded">
              Clear All
            </button>
          </div>
          <div className="max-h-64 overflow-y-auto">
            {sensors.map(sensor => {
              const Icon = sensor.icon
              const isSelected = selectedSensors.includes(sensor.id)
              return (
                <button
                  key={sensor.id}
                  onClick={() => toggleSensor(sensor.id)}
                  className="w-full flex items-center gap-3 px-4 py-2 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors"
                >
                  <div className={`w-5 h-5 border-2 rounded flex items-center justify-center ${
                    isSelected ? `bg-${sensor.color}-500 border-${sensor.color}-500` : 'border-gray-300'
                  }`}>
                    {isSelected && <Check size={12} className="text-white" />}
                  </div>
                  <Icon size={16} className={`text-${sensor.color}-500`} />
                  <span className="flex-1 text-left">{sensor.name}</span>
                  <span className="text-xs text-gray-400">{sensor.unit}</span>
                </button>
              )
            })}
          </div>
        </motion.div>
      )}
    </div>
  )
}

export default SensorSelector