import React, { createContext, useState, useContext, useEffect } from 'react'

const AppContext = createContext()

export const useAppContext = () => {
  const context = useContext(AppContext)
  if (!context) {
    throw new Error('useAppContext must be used within AppProvider')
  }
  return context
}

export const AppProvider = ({ children }) => {
  const [isSidebarOpen, setIsSidebarOpen] = useState(true)
  const [selectedMachine, setSelectedMachine] = useState('all')
  const [refreshInterval, setRefreshInterval] = useState(5000)
  const [notifications, setNotifications] = useState([])

  useEffect(() => {
    const savedSidebarState = localStorage.getItem('sidebarOpen')
    if (savedSidebarState !== null) {
      setIsSidebarOpen(savedSidebarState === 'true')
    }
  }, [])

  const toggleSidebar = () => {
    setIsSidebarOpen(prev => {
      const newState = !prev
      localStorage.setItem('sidebarOpen', newState)
      return newState
    })
  }

  const addNotification = (notification) => {
    setNotifications(prev => [notification, ...prev].slice(0, 50))
    setTimeout(() => {
      setNotifications(prev => prev.filter(n => n.id !== notification.id))
    }, 5000)
  }

  const clearNotifications = () => {
    setNotifications([])
  }

  return (
    <AppContext.Provider value={{
      isSidebarOpen,
      toggleSidebar,
      selectedMachine,
      setSelectedMachine,
      refreshInterval,
      setRefreshInterval,
      notifications,
      addNotification,
      clearNotifications
    }}>
      {children}
    </AppContext.Provider>
  )
}