import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { ChevronDown, ChevronUp, Search, Filter, Calendar } from 'lucide-react'

const AnomalyTable = ({ anomalies }) => {
  const [sortField, setSortField] = useState('timestamp')
  const [sortDirection, setSortDirection] = useState('desc')
  const [searchTerm, setSearchTerm] = useState('')

  if (!anomalies || anomalies.length === 0) {
    return (
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6 text-center">
        <p className="text-gray-500">No anomaly records yet</p>
      </div>
    )
  }

  const handleSort = (field) => {
    if (sortField === field) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc')
    } else {
      setSortField(field)
      setSortDirection('asc')
    }
  }

  const filteredAnomalies = anomalies
    .filter(a => 
      a.machine_id?.toLowerCase().includes(searchTerm.toLowerCase()) ||
      a.severity?.toLowerCase().includes(searchTerm.toLowerCase())
    )
    .sort((a, b) => {
      let aVal = a[sortField]
      let bVal = b[sortField]
      if (sortField === 'timestamp') {
        aVal = new Date(aVal)
        bVal = new Date(bVal)
      }
      if (sortDirection === 'asc') {
        return aVal > bVal ? 1 : -1
      }
      return aVal < bVal ? 1 : -1
    })

  const getSeverityBadge = (severity) => {
    const colors = {
      CRITICAL: 'bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200',
      HIGH: 'bg-orange-100 text-orange-800 dark:bg-orange-900 dark:text-orange-200',
      MEDIUM: 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200',
      LOW: 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200',
    }
    return colors[severity] || colors.LOW
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 overflow-hidden"
    >
      <div className="p-4 border-b border-gray-200 dark:border-gray-700">
        <div className="flex flex-col sm:flex-row justify-between gap-3">
          <h3 className="font-semibold dark:text-white">Anomaly Detection History</h3>
          <div className="flex gap-2">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" size={16} />
              <input
                type="text"
                placeholder="Search..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="pl-9 pr-4 py-1 border border-gray-300 dark:border-gray-600 rounded-lg text-sm dark:bg-gray-700 dark:text-white"
              />
            </div>
            <button className="p-1.5 border border-gray-300 dark:border-gray-600 rounded-lg">
              <Filter size={16} />
            </button>
            <button className="p-1.5 border border-gray-300 dark:border-gray-600 rounded-lg">
              <Calendar size={16} />
            </button>
          </div>
        </div>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full">
          <thead className="bg-gray-50 dark:bg-gray-700/50">
            <tr>
              {['timestamp', 'machine_id', 'severity', 'anomaly_score', 'affected_sensors'].map((field) => (
                <th
                  key={field}
                  onClick={() => handleSort(field)}
                  className="px-4 py-3 text-left text-xs font-medium text-gray-500 dark:text-gray-400 uppercase tracking-wider cursor-pointer hover:bg-gray-100 dark:hover:bg-gray-700"
                >
                  <div className="flex items-center gap-1">
                    {field.replace('_', ' ')}
                    {sortField === field && (
                      sortDirection === 'asc' ? <ChevronUp size={14} /> : <ChevronDown size={14} />
                    )}
                  </div>
                </th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-200 dark:divide-gray-700">
            {filteredAnomalies.map((anomaly, idx) => (
              <tr key={idx} className="hover:bg-gray-50 dark:hover:bg-gray-700/50">
                <td className="px-4 py-3 text-sm dark:text-gray-300">
                  {new Date(anomaly.timestamp).toLocaleString()}
                </td>
                <td className="px-4 py-3 text-sm font-medium dark:text-white">
                  {anomaly.machine_id}
                </td>
                <td className="px-4 py-3">
                  <span className={`px-2 py-1 text-xs rounded-full ${getSeverityBadge(anomaly.severity)}`}>
                    {anomaly.severity}
                  </span>
                </td>
                <td className="px-4 py-3 text-sm dark:text-gray-300">
                  {(anomaly.anomaly_score * 100).toFixed(1)}%
                </td>
                <td className="px-4 py-3 text-sm dark:text-gray-300">
                  {anomaly.affected_sensors?.join(', ') || '-'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="p-4 border-t border-gray-200 dark:border-gray-700 text-sm text-gray-500">
        Showing {filteredAnomalies.length} of {anomalies.length} records
      </div>
    </motion.div>
  )
}

export default AnomalyTable