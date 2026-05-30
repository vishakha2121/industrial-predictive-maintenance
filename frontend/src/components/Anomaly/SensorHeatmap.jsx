import React, { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'

const SensorHeatmap = ({ data }) => {
  const canvasRef = useRef(null)

  useEffect(() => {
    if (!data || data.length === 0) return

    const canvas = canvasRef.current
    const ctx = canvas.getContext('2d')
    const width = canvas.width
    const height = canvas.height

    // Clear canvas
    ctx.fillStyle = '#1f2937'
    ctx.fillRect(0, 0, width, height)

    // Draw heatmap
    const sensors = ['temperature', 'vibration', 'pressure', 'rpm']
    const cellWidth = width / sensors.length
    const cellHeight = height / Math.min(data.length, 20)

    data.slice(0, 20).forEach((reading, rowIndex) => {
      sensors.forEach((sensor, colIndex) => {
        let value = reading.sensor_data?.[sensor] || 0
        if (sensor === 'temperature') value = (value - 60) / 60
        if (sensor === 'vibration') value = value / 5
        if (sensor === 'pressure') value = Math.abs(value - 101.3) / 20
        if (sensor === 'rpm') value = (value - 1000) / 2000
        
        const intensity = Math.min(1, Math.max(0, value))
        
        // Color scale: green -> yellow -> red
        const r = Math.min(255, Math.floor(255 * intensity * 2))
        const g = Math.min(255, Math.floor(255 * (1 - intensity)))
        const b = 0
        
        ctx.fillStyle = `rgb(${r}, ${g}, ${b})`
        ctx.fillRect(
          colIndex * cellWidth,
          rowIndex * cellHeight,
          cellWidth - 1,
          cellHeight - 1
        )
      })
    })

    // Draw labels
    ctx.fillStyle = '#ffffff'
    ctx.font = '10px Arial'
    sensors.forEach((sensor, idx) => {
      ctx.fillText(sensor, idx * cellWidth + 5, 15)
    })

  }, [data])

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
    >
      <h3 className="font-semibold dark:text-white mb-3">Sensor Correlation Heatmap</h3>
      <canvas
        ref={canvasRef}
        width={400}
        height={300}
        className="w-full h-auto rounded-lg"
      />
      <p className="text-xs text-gray-500 mt-3">
        Color intensity indicates anomaly severity (green=normal, red=anomaly)
      </p>
    </motion.div>
  )
}

export default SensorHeatmap