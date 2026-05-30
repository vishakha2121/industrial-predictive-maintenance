import React, { useState } from 'react'
import SimulationController from '../components/Simulation/SimulationController'
import LiveSensorFeed from '../components/Simulation/LiveSensorFeed'
import SensorSelector from '../components/Simulation/SensorSelector'

const SimulationPage = () => {
  const [readings, setReadings] = useState([])
  const [selectedSensors, setSelectedSensors] = useState(['temperature', 'vibration', 'pressure', 'rpm'])

  const handleDataReceived = (data) => {
    setReadings(prev => [data, ...prev].slice(0, 100))
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold dark:text-white">IoT Simulation</h1>
        <p className="text-gray-500">Generate and stream real-time simulated sensor data</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1">
          <SimulationController onDataReceived={handleDataReceived} />
        </div>
        <div className="lg:col-span-2">
          <div className="mb-4">
            <SensorSelector 
              selectedSensors={selectedSensors}
              onSelect={setSelectedSensors}
            />
          </div>
          <LiveSensorFeed readings={readings} />
        </div>
      </div>
    </div>
  )
}

export default SimulationPage