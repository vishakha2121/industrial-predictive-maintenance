import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { FileText, Download, Calendar, Filter, BarChart3, TrendingUp, AlertTriangle } from 'lucide-react'
import { dashboardAPI } from '../services/dashboardAPI'

const ReportsPage = () => {
  const [reports, setReports] = useState([])
  const [dateRange, setDateRange] = useState('week')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchReports()
  }, [dateRange])

  const fetchReports = async () => {
    setLoading(true)
    try {
      const data = await dashboardAPI.getReports(dateRange)
      setReports(data)
    } catch (error) {
      console.error('Reports error:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = (reportId) => {
    // Simulate download
    alert(`Downloading report ${reportId}`)
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h1 className="text-2xl font-bold dark:text-white">Reports & Analytics</h1>
          <p className="text-gray-500">Historical data analysis and performance reports</p>
        </div>
        <div className="flex gap-3">
          <select
            value={dateRange}
            onChange={(e) => setDateRange(e.target.value)}
            className="px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700 dark:text-white"
          >
            <option value="day">Last 24 Hours</option>
            <option value="week">Last Week</option>
            <option value="month">Last Month</option>
            <option value="quarter">Last Quarter</option>
          </select>
          <button className="px-4 py-2 btn-primary flex items-center gap-2">
            <Filter size={16} />
            Filter
          </button>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="card">
          <div className="flex items-center gap-2 mb-2">
            <AlertTriangle className="text-red-500" size={20} />
            <h3 className="font-semibold">Total Anomalies</h3>
          </div>
          <p className="text-2xl font-bold">47</p>
          <p className="text-sm text-gray-500">+12% from last period</p>
        </div>
        <div className="card">
          <div className="flex items-center gap-2 mb-2">
            <TrendingUp className="text-green-500" size={20} />
            <h3 className="font-semibold">Avg. Health Score</h3>
          </div>
          <p className="text-2xl font-bold">82.4%</p>
          <p className="text-sm text-gray-500">-3% from last period</p>
        </div>
        <div className="card">
          <div className="flex items-center gap-2 mb-2">
            <BarChart3 className="text-blue-500" size={20} />
            <h3 className="font-semibold">Maintenance Savings</h3>
          </div>
          <p className="text-2xl font-bold">₹2.4L</p>
          <p className="text-sm text-gray-500">Estimated cost avoidance</p>
        </div>
      </div>

      {/* Reports List */}
      <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 overflow-hidden">
        <div className="p-4 border-b border-gray-200 dark:border-gray-700">
          <h3 className="font-semibold">Generated Reports</h3>
        </div>
        <div className="divide-y divide-gray-200 dark:divide-gray-700">
          {[
            { id: 1, name: 'Monthly Maintenance Report - November 2024', date: '2024-11-30', type: 'PDF', size: '2.4 MB' },
            { id: 2, name: 'Anomaly Detection Summary - Week 48', date: '2024-11-29', type: 'PDF', size: '1.8 MB' },
            { id: 3, name: 'RUL Forecast - Q4 2024', date: '2024-11-28', type: 'Excel', size: '3.1 MB' },
            { id: 4, name: 'Machine Health Dashboard Export', date: '2024-11-27', type: 'CSV', size: '0.9 MB' },
            { id: 5, name: 'Predictive Maintenance Report', date: '2024-11-26', type: 'PDF', size: '4.2 MB' },
          ].map(report => (
            <div key={report.id} className="flex items-center justify-between p-4 hover:bg-gray-50 dark:hover:bg-gray-700/50">
              <div className="flex items-center gap-3">
                <FileText className="text-primary-500" size={24} />
                <div>
                  <p className="font-medium dark:text-white">{report.name}</p>
                  <div className="flex gap-3 text-xs text-gray-500">
                    <span>{report.date}</span>
                    <span>{report.type}</span>
                    <span>{report.size}</span>
                  </div>
                </div>
              </div>
              <button
                onClick={() => handleDownload(report.id)}
                className="p-2 text-gray-400 hover:text-primary-600 rounded-lg"
              >
                <Download size={18} />
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* Schedule Reports */}
      <div className="card">
        <h3 className="font-semibold mb-3">Schedule Automated Reports</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium mb-1">Report Type</label>
            <select className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700">
              <option>Maintenance Summary</option>
              <option>Anomaly Report</option>
              <option>RUL Forecast</option>
              <option>Health Dashboard</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium mb-1">Frequency</label>
            <select className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg dark:bg-gray-700">
              <option>Daily</option>
              <option>Weekly</option>
              <option>Monthly</option>
              <option>Quarterly</option>
            </select>
          </div>
        </div>
        <div className="mt-4 flex gap-3">
          <button className="btn-primary">Schedule Report</button>
          <button className="btn-secondary">Email Settings</button>
        </div>
      </div>
    </div>
  )
}

export default ReportsPage