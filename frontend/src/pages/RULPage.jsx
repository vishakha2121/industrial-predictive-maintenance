import React from 'react'
import RULEstimator from '../components/RUL/RULEstimator'

const RULPage = () => {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold dark:text-white">Remaining Useful Life (RUL)</h1>
        <p className="text-gray-500">Estimate remaining operational hours before failure</p>
      </div>
      <RULEstimator />
    </div>
  )
}

export default RULPage