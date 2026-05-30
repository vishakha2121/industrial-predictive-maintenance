import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Globe, Bell, Database, Zap, Key, Moon, Sun, Save, RotateCcw } from 'lucide-react'
import { useThemeContext } from '../context/ThemeContext'
import toast from 'react-hot-toast'

const SettingsPage = () => {
  const { isDarkMode, toggleTheme } = useThemeContext()
  
  const [notifications, setNotifications] = useState({
    email: true,
    push: true,
    anomaly: true,
    maintenance: true
  })
  
  const [apiSettings, setApiSettings] = useState({
    endpoint: 'http://localhost:8000/api/v1',
    apiKey: '••••••••'
  })
  
  const [dataSettings, setDataSettings] = useState({
    autoSaveInterval: '5',
    dataRetention: '90'
  })
  
  const [mlSettings, setMlSettings] = useState({
    predictionThreshold: '0.5',
    anomalySensitivity: 'medium'
  })
  
  const [isSaving, setIsSaving] = useState(false)

  useEffect(() => {
    loadSavedSettings()
  }, [])

  const loadSavedSettings = () => {
    try {
      const savedNotifications = localStorage.getItem('notification_settings')
      if (savedNotifications) setNotifications(JSON.parse(savedNotifications))
    } catch (error) {
      console.error('Error loading settings:', error)
    }
  }

  const handleNotificationChange = (key) => {
    setNotifications(prev => ({ ...prev, [key]: !prev[key] }))
    toast.success(`${key} notifications ${!notifications[key] ? 'enabled' : 'disabled'}`)
  }

  const handleSave = async () => {
    setIsSaving(true)
    try {
      localStorage.setItem('notification_settings', JSON.stringify(notifications))
      localStorage.setItem('api_settings', JSON.stringify(apiSettings))
      localStorage.setItem('data_settings', JSON.stringify(dataSettings))
      localStorage.setItem('ml_settings', JSON.stringify(mlSettings))
      await new Promise(resolve => setTimeout(resolve, 1000))
      toast.success('All settings saved successfully!')
    } catch (error) {
      toast.error('Failed to save settings')
    } finally {
      setIsSaving(false)
    }
  }

  const handleReset = () => {
    setNotifications({ email: true, push: true, anomaly: true, maintenance: true })
    setApiSettings({ endpoint: 'http://localhost:8000/api/v1', apiKey: '••••••••' })
    setDataSettings({ autoSaveInterval: '5', dataRetention: '90' })
    setMlSettings({ predictionThreshold: '0.5', anomalySensitivity: 'medium' })
    toast.success('Settings reset to defaults')
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <div>
          <h1 className="text-2xl font-bold">Settings</h1>
          <p className="text-gray-500">Configure application preferences and integrations</p>
        </div>
        <div className="flex gap-3">
          <button onClick={handleReset} className="px-4 py-2 bg-gray-200 hover:bg-gray-300 rounded-lg flex items-center gap-2">
            <RotateCcw size={16} /> Reset All
          </button>
          <button onClick={handleSave} disabled={isSaving} className="px-6 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg flex items-center gap-2">
            {isSaving ? <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" /> : <Save size={16} />}
            Save All
          </button>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        <div className="lg:col-span-3 space-y-6">
          {/* Appearance Section */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center gap-2 mb-4 pb-2 border-b">
              <Globe size={20} className="text-blue-500" />
              <h2 className="text-lg font-semibold">Appearance</h2>
            </div>
            <div className="flex items-center justify-between">
              <label className="text-sm font-medium">Theme</label>
              <div className="flex items-center gap-3">
                <button onClick={toggleTheme} className={`relative w-12 h-6 rounded-full transition-colors ${isDarkMode ? 'bg-blue-600' : 'bg-gray-300'}`}>
                  <span className={`absolute top-1 w-4 h-4 bg-white rounded-full transition-transform ${isDarkMode ? 'translate-x-7' : 'translate-x-1'}`} />
                </button>
                <span className="text-sm text-gray-600">{isDarkMode ? 'Dark mode' : 'Light mode'}</span>
              </div>
            </div>
          </div>

          {/* Notifications Section */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center gap-2 mb-4 pb-2 border-b">
              <Bell size={20} className="text-blue-500" />
              <h2 className="text-lg font-semibold">Notifications</h2>
            </div>
            <div className="space-y-3">
              {Object.entries(notifications).map(([key, value]) => (
                <div key={key} className="flex items-center justify-between">
                  <label className="text-sm font-medium">{key.charAt(0).toUpperCase() + key.slice(1)} Alerts</label>
                  <input type="checkbox" checked={value} onChange={() => handleNotificationChange(key)} className="w-4 h-4 text-blue-600 rounded" />
                </div>
              ))}
            </div>
          </div>

          {/* API Configuration Section */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center gap-2 mb-4 pb-2 border-b">
              <Key size={20} className="text-blue-500" />
              <h2 className="text-lg font-semibold">API Configuration</h2>
            </div>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">API Endpoint</label>
                <input type="text" value={apiSettings.endpoint} onChange={(e) => setApiSettings({ ...apiSettings, endpoint: e.target.value })} className="w-full px-3 py-2 border border-gray-300 rounded-lg" />
              </div>
            </div>
          </div>

          {/* Data Management Section */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center gap-2 mb-4 pb-2 border-b">
              <Database size={20} className="text-blue-500" />
              <h2 className="text-lg font-semibold">Data Management</h2>
            </div>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Auto-save Interval (minutes)</label>
                <select value={dataSettings.autoSaveInterval} onChange={(e) => setDataSettings({ ...dataSettings, autoSaveInterval: e.target.value })} className="w-full px-3 py-2 border border-gray-300 rounded-lg">
                  {['1', '5', '10', '30', '60'].map(opt => <option key={opt} value={opt}>{opt}</option>)}
                </select>
              </div>
            </div>
          </div>

          {/* ML Model Settings */}
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 p-6">
            <div className="flex items-center gap-2 mb-4 pb-2 border-b">
              <Zap size={20} className="text-blue-500" />
              <h2 className="text-lg font-semibold">ML Model Settings</h2>
            </div>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium mb-1">Prediction Threshold</label>
                <div className="flex items-center gap-3">
                  <input type="range" min="0" max="1" step="0.05" value={mlSettings.predictionThreshold} onChange={(e) => setMlSettings({ ...mlSettings, predictionThreshold: e.target.value })} className="flex-1" />
                  <span className="text-sm font-medium w-12">{parseFloat(mlSettings.predictionThreshold) * 100}%</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default SettingsPage