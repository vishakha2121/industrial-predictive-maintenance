import React from 'react'
import { motion } from 'framer-motion'
import { AlertTriangle, Bell, Calendar, CheckCircle, X } from 'lucide-react'
import toast from 'react-hot-toast'

const MaintenanceAlert = ({ urgency, action }) => {
  const [dismissed, setDismissed] = React.useState(false)

  if (dismissed) return null

  const getAlertConfig = () => {
    switch(urgency) {
      case 'CRITICAL':
        return {
          icon: AlertTriangle,
          color: 'red',
          bg: 'bg-red-50 dark:bg-red-900/20',
          border: 'border-red-500',
          title: 'Critical Maintenance Required!'
        }
      case 'HIGH':
        return {
          icon: Bell,
          color: 'orange',
          bg: 'bg-orange-50 dark:bg-orange-900/20',
          border: 'border-orange-500',
          title: 'High Priority Maintenance'
        }
      default:
        return {
          icon: Calendar,
          color: 'yellow',
          bg: 'bg-yellow-50 dark:bg-yellow-900/20',
          border: 'border-yellow-500',
          title: 'Maintenance Recommended'
        }
    }
  }

  const config = getAlertConfig()
  const Icon = config.icon

  const handleSchedule = () => {
    toast.success('Maintenance scheduled successfully')
    setDismissed(true)
  }

  const handleDismiss = () => {
    setDismissed(true)
    toast('Alert dismissed', { icon: '🔕' })
  }

  return (
    <motion.div
      initial={{ opacity: 0, x: 20 }}
      animate={{ opacity: 1, x: 0 }}
      exit={{ opacity: 0, x: 20 }}
      className={`${config.bg} border-l-4 ${config.border} rounded-lg p-4`}
    >
      <div className="flex items-start gap-3">
        <Icon className={`text-${config.color}-500 mt-0.5`} size={20} />
        <div className="flex-1">
          <h4 className={`font-semibold text-${config.color}-800 dark:text-${config.color}-200`}>
            {config.title}
          </h4>
          <p className="text-sm text-gray-600 dark:text-gray-300 mt-1">{action}</p>
          <div className="flex gap-3 mt-3">
            <button
              onClick={handleSchedule}
              className="text-sm bg-primary-600 hover:bg-primary-700 text-white px-3 py-1 rounded"
            >
              Schedule Maintenance
            </button>
            <button
              onClick={handleDismiss}
              className="text-sm text-gray-500 hover:text-gray-700 px-3 py-1 rounded"
            >
              Dismiss
            </button>
          </div>
        </div>
        <button onClick={handleDismiss} className="text-gray-400 hover:text-gray-600">
          <X size={16} />
        </button>
      </div>
    </motion.div>
  )
}

export default MaintenanceAlert