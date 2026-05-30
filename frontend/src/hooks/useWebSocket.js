import { useEffect, useState, useRef } from 'react'
import { wsService } from '../services/websocket'

export const useWebSocket = (topic, onMessage) => {
  const [isConnected, setIsConnected] = useState(false)
  const [lastMessage, setLastMessage] = useState(null)
  const messageHandler = useRef(null)

  useEffect(() => {
    const handleMessage = (data) => {
      setLastMessage(data)
      if (onMessage) onMessage(data)
    }

    wsService.on(topic, handleMessage)
    messageHandler.current = handleMessage

    const checkConnection = setInterval(() => {
      setIsConnected(wsService.isConnected())
    }, 1000)

    return () => {
      if (messageHandler.current) {
        wsService.off(topic, messageHandler.current)
      }
      clearInterval(checkConnection)
    }
  }, [topic, onMessage])

  const sendMessage = (data) => {
    wsService.send({ topic, ...data })
  }

  return { isConnected, lastMessage, sendMessage }
}