import React from 'react'
import { motion } from 'framer-motion'
import { 
  Activity, 
  AlertTriangle, 
  Clock, 
  TrendingUp,
  TrendingDown,
  Minus
} from 'lucide-react'

const LiveMetrics = ({ metrics }) => {
  const cards = [
    {
      title: 'Overall Health Score',
      value: metrics?.health_score || 87,
      unit: '%',
      icon: Activity,
      color: 'text-green-500',
      bg: 'bg-green-50 dark:bg-green-900/20',
      trend: metrics?.health_trend || 'stable',
    },
    {
      title: 'Active Alerts',
      value: metrics?.total_alerts || 3,
      unit: '',
      icon: AlertTriangle,
      color: 'text-red-500',
      bg: 'bg-red-50 dark:bg-red-900/20',
      trend: metrics?.alert_trend || 'increasing',
    },
    {
      title: 'Avg. RUL',
      value: metrics?.average_rul || 142,
      unit: 'hrs',
      icon: Clock,
      color: 'text-blue-500',
      bg: 'bg-blue-50 dark:bg-blue-900/20',
      trend: metrics?.rul_trend || 'decreasing',
    },
    {
      title: 'Active Machines',
      value: metrics?.active_machines || 12,
      unit: '',
      icon: Activity,
      color: 'text-purple-500',
      bg: 'bg-purple-50 dark:bg-purple-900/20',
      trend: 'stable',
    },
  ]

  const getTrendIcon = (trend) => {
    if (trend === 'increasing') return <TrendingUp size={14} className="text-red-500" />
    if (trend === 'decreasing') return <TrendingDown size={14} className="text-green-500" />
    return <Minus size={14} className="text-gray-500" />
  }

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      {cards.map((card, index) => (
        <motion.div
          key={card.title}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: index * 0.1 }}
          className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-5"
        >
          <div className="flex items-start justify-between">
            <div>
              <p className="text-sm text-gray-500 dark:text-gray-400">{card.title}</p>
              <div className="flex items-baseline gap-1 mt-2">
                <span className="text-2xl font-bold dark:text-white">{card.value}</span>
                <span className="text-sm text-gray-500">{card.unit}</span>
              </div>
            </div>
            <div className={`p-3 rounded-lg ${card.bg}`}>
              <card.icon className={card.color} size={20} />
            </div>
          </div>
          <div className="flex items-center gap-2 mt-3">
            {getTrendIcon(card.trend)}
            <span className="text-xs text-gray-500">
              {card.trend === 'increasing' ? 'Increasing' : 
               card.trend === 'decreasing' ? 'Decreasing' : 'Stable'} 
              from last hour
            </span>
          </div>
        </motion.div>
      ))}
    </div>
  )
}

export default LiveMetrics