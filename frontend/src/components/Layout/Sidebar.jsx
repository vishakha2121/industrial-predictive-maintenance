import React from 'react'
import { NavLink } from 'react-router-dom'
import { 
  LayoutDashboard, AlertTriangle, Clock, Activity, 
  FileText, Settings, Upload, HelpCircle, Cpu 
} from 'lucide-react'
import { useAppContext } from '../../context/AppContext'

const Sidebar = () => {
  const { isSidebarOpen } = useAppContext()

  const menuItems = [
    { path: '/', icon: LayoutDashboard, label: 'Dashboard' },
    { path: '/prediction', icon: AlertTriangle, label: 'Failure Prediction' },
    { path: '/rul', icon: Clock, label: 'RUL Estimation' },
    { path: '/anomaly', icon: Activity, label: 'Anomaly Detection' },
    { path: '/simulation', icon: Cpu, label: 'IoT Simulation' },
    { path: '/reports', icon: FileText, label: 'Reports' },
    { path: '/upload', icon: Upload, label: 'Data Upload' },
    { path: '/settings', icon: Settings, label: 'Settings' },
  ]

  return (
    <aside className={`fixed left-0 top-16 h-full bg-white shadow-lg transition-all duration-300 z-40 ${
      isSidebarOpen ? 'w-64' : 'w-20'
    }`}>
      <nav className="flex-1 py-4">
        {menuItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 mx-2 rounded-lg transition-colors ${
                isActive
                  ? 'bg-blue-50 text-blue-600'
                  : 'text-gray-600 hover:bg-gray-100'
              }`
            }
          >
            <item.icon size={20} />
            {isSidebarOpen && <span className="text-sm">{item.label}</span>}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}

export default Sidebar