import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import DashboardPage from '../pages/DashboardPage'
import PredictionPage from '../pages/PredictionPage'
import RULPage from '../pages/RULPage'
import AnomalyPage from '../pages/AnomalyPage'
import SimulationPage from '../pages/SimulationPage'
import ReportsPage from '../pages/ReportsPage'
import SettingsPage from '../pages/SettingsPage'
import ErrorBoundary from '../components/Common/ErrorBoundary'

const AppRoutes = () => {
  return (
    <ErrorBoundary>
      <Routes>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/dashboard" element={<Navigate to="/" replace />} />
        <Route path="/prediction" element={<PredictionPage />} />
        <Route path="/rul" element={<RULPage />} />
        <Route path="/anomaly" element={<AnomalyPage />} />
        <Route path="/simulation" element={<SimulationPage />} />
        <Route path="/reports" element={<ReportsPage />} />
        <Route path="/settings" element={<SettingsPage />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </ErrorBoundary>
  )
}

export default AppRoutes