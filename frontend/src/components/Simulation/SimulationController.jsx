import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Play, Pause, Square, Activity, Zap, Cpu, RefreshCw } from 'lucide-react'
import { simulationAPI } from '../../services/api'
import toast from 'react-hot-toast'

const SimulationController = ({ onDataReceived }) => {
  const [isRunning, setIsRunning] = useState(false)
  const [machineId, setMachineId] = useState('SIM-001')
  const [interval, setInterval] = useState(1)
  const [stats, setStats] = useState({
    readingsGenerated: 0,
    anomaliesDetected: 0,
    avgHealthScore: 100
  })
  const [ws, setWs] = useState(null)

  useEffect(() => {
    if (isRunning) {
      // Connect to WebSocket for real-time data
      const websocket = new WebSocket(`ws://localhost:8000/ws/simulation/${machineId}`)
      
      websocket.onopen = () => {
        console.log('Simulation WebSocket connected')
        toast.success('Simulation started')
      }
      
      websocket.onmessage = (event) => {
        const data = JSON.parse(event.data)
        if (data.type === 'sensor_reading' && onDataReceived) {
          onDataReceived(data.data)
          setStats(prev => ({
            ...prev,
            readingsGenerated: prev.readingsGenerated + 1,
            avgHealthScore: (prev.avgHealthScore * prev.readingsGenerated + (data.data.health_score || 100)) / (prev.readingsGenerated + 1)
          }))
        }
      }
      
      websocket.onerror = (error) => {
        console.error('WebSocket error:', error)
        toast.error('Simulation connection error')
      }
      
      setWs(websocket)
    } else {
      if (ws) {
        ws.close()
        setWs(null)
      }
    }
    
    return () => {
      if (ws) {
        ws.close()
      }
    }
  }, [isRunning, machineId])

  const startSimulation = async () => {
    try {
      await simulationAPI.start(machineId, interval)
      setIsRunning(true)
    } catch (error) {
      console.error('Start simulation error:', error)
      toast.error('Failed to start simulation')
    }
  }

  const stopSimulation = async () => {
    try {
      await simulationAPI.stop(machineId)
      setIsRunning(false)
      toast.success('Simulation stopped')
    } catch (error) {
      console.error('Stop simulation error:', error)
      toast.error('Failed to stop simulation')
    }
  }

  const resetStats = () => {
    setStats({
      readingsGenerated: 0,
      anomaliesDetected: 0,
      avgHealthScore: 100
    })
    toast('Stats reset', { icon: '🔄' })
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6"
    >
      <div className="flex items-center gap-3 mb-6">
        <div className="p-2 bg-green-100 dark:bg-green-900/30 rounded-lg">
          <Cpu className="text-green-600" size={24} />
        </div>
        <div>
          <h2 className="text-xl font-bold dark:text-white">IoT Simulation Controller</h2>
          <p className="text-sm text-gray-500">Generate real-time sensor data stream</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Controls */}
        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium mb-2 dark:text-gray-300">Machine ID</label>
            <input
              type="text"
              value={machineId}
              onChange={(e) => setMachineId(e.target.value)}
              disabled={isRunning}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white disabled:opacity-50"
            />
          </div>
          
          <div>
            <label className="block text-sm font-medium mb-2 dark:text-gray-300">Interval (seconds)</label>
            <input
              type="number"
              value={interval}
              onChange={(e) => setInterval(parseFloat(e.target.value))}
              disabled={isRunning}
              min={0.5}
              max={5}
              step={0.5}
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white disabled:opacity-50"
            />
          </div>

          <div className="flex gap-3">
            {!isRunning ? (
              <button
                onClick={startSimulation}
                className="flex-1 bg-green-600 hover:bg-green-700 text-white py-2 rounded-lg flex items-center justify-center gap-2"
              >
                <Play size={16} />
                Start Simulation
              </button>
            ) : (
              <button
                onClick={stopSimulation}
                className="flex-1 bg-red-600 hover:bg-red-700 text-white py-2 rounded-lg flex items-center justify-center gap-2"
              >
                <Square size={16} />
                Stop Simulation
              </button>
            )}
            <button
              onClick={resetStats}
              className="px-4 bg-gray-200 dark:bg-gray-700 hover:bg-gray-300 dark:hover:bg-gray-600 rounded-lg"
            >
              <RefreshCw size={16} />
            </button>
          </div>
        </div>

        {/* Stats */}
        <div className="md:col-span-2">
          <h3 className="font-semibold mb-3 dark:text-white">Simulation Statistics</h3>
          <div className="grid grid-cols-3 gap-3">
            <div className="bg-gray-50 dark:bg-gray-700/50 rounded-lg p-3 text-center">
              <Activity className="mx-auto mb-2 text-blue-500" size={20} />
              <p className="text-2xl font-bold">{stats.readingsGenerated}</p>
              <p className="text-xs text-gray-500">Readings Generated</p>
            </div>
            <div className="bg-gray-50 dark:bg-gray-700/50 rounded-lg p-3 text-center">
              <Zap className="mx-auto mb-2 text-yellow-500" size={20} />
              <p className="text-2xl font-bold">{stats.anomaliesDetected}</p>
              <p className="text-xs text-gray-500">Anomalies Detected</p>
            </div>
            <div className="bg-gray-50 dark:bg-gray-700/50 rounded-lg p-3 text-center">
              <Activity className="mx-auto mb-2 text-green-500" size={20} />
              <p className="text-2xl font-bold">{stats.avgHealthScore.toFixed(1)}%</p>
              <p className="text-xs text-gray-500">Avg Health Score</p>
            </div>
          </div>
          {isRunning && (
            <div className="mt-3 p-2 bg-green-50 dark:bg-green-900/20 rounded-lg text-center">
              <span className="inline-flex items-center gap-2 text-sm text-green-700 dark:text-green-300">
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
                Simulation actively streaming data...
              </span>
            </div>
          )}
        </div>
      </div>
    </motion.div>
  )
}

export default SimulationController