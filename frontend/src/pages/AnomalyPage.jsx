import React from 'react'
import AnomalyDetector from '../components/Anomaly/AnomalyDetector'

const AnomalyPage = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold dark:text-white">Anomaly Detection</h1>
        <p className="text-gray-500">Detect abnormal patterns in sensor data using Isolation Forest</p>
      </div>
      <AnomalyDetector />
    </div>
  )
}

export default AnomalyPage