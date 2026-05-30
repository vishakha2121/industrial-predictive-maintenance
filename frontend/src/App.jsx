import React, { useEffect } from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import AppRoutes from './routes/AppRoutes'
import Sidebar from './components/Layout/Sidebar'
import Navbar from './components/Layout/Navbar'
import Footer from './components/Layout/Footer'
import { useAppContext } from './context/AppContext'
import { useThemeContext } from './context/ThemeContext'

function App() {
  const { isSidebarOpen } = useAppContext()
  const { isDarkMode } = useThemeContext()

  useEffect(() => {
    if (isDarkMode) {
      document.documentElement.classList.add('dark')
    } else {
      document.documentElement.classList.remove('dark')
    }
  }, [isDarkMode])

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors duration-300">
      <Navbar />
      <div className="flex">
        <Sidebar />
        <main 
          className={`flex-1 transition-all duration-300 ${
            isSidebarOpen ? 'ml-64' : 'ml-20'
          }`}
        >
          <div className="p-6 mt-16">
            <AppRoutes />
          </div>
          <Footer />
        </main>
      </div>
    </div>
  )
}

export default App