"""
WebSocket connection manager for real-time communication
"""

from fastapi import WebSocket
from typing import Dict, List, Any
import asyncio
import json
import logging

logger = logging.getLogger(__name__)

class WebSocketManager:
    """Manages WebSocket connections and broadcasting"""
    
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.connection_groups: Dict[str, List[str]] = {}
    
    async def connect(self, websocket: WebSocket, client_id: str, group: str = "default"):
        """Accept and store WebSocket connection"""
        await websocket.accept()
        self.active_connections[client_id] = websocket
        
        # Add to group
        if group not in self.connection_groups:
            self.connection_groups[group] = []
        self.connection_groups[group].append(client_id)
        
        logger.info(f"WebSocket connected: {client_id} (group: {group})")
    
    def disconnect(self, client_id: str):
        """Remove WebSocket connection"""
        if client_id in self.active_connections:
            del self.active_connections[client_id]
        
        # Remove from groups
        for group, clients in self.connection_groups.items():
            if client_id in clients:
                clients.remove(client_id)
        
        logger.info(f"WebSocket disconnected: {client_id}")
    
    async def send_personal(self, message: Any, client_id: str):
        """Send message to specific client"""
        if client_id in self.active_connections:
            try:
                await self.active_connections[client_id].send_json(message)
            except Exception as e:
                logger.error(f"Error sending to {client_id}: {e}")
                self.disconnect(client_id)
    
    async def broadcast(self, message: Any, group: str = None):
        """Broadcast message to all or specific group"""
        connections_to_send = []
        
        if group:
            # Send to specific group
            for client_id in self.connection_groups.get(group, []):
                if client_id in self.active_connections:
                    connections_to_send.append((client_id, self.active_connections[client_id]))
        else:
            # Send to all
            connections_to_send = list(self.active_connections.items())
        
        # Send messages concurrently
        tasks = []
        for client_id, connection in connections_to_send:
            tasks.append(self._safe_send(connection, message, client_id))
        
        if tasks:
            await asyncio.gather(*tasks)
    
    async def _safe_send(self, websocket: WebSocket, message: Any, client_id: str):
        """Safely send message with error handling"""
        try:
            await websocket.send_json(message)
        except Exception as e:
            logger.error(f"Error broadcasting to {client_id}: {e}")
            self.disconnect(client_id)
    
    async def broadcast_to_group(self, group: str, message: Any):
        """Broadcast to specific group"""
        await self.broadcast(message, group=group)
    
    async def close_all_connections(self):
        """Close all active connections"""
        for client_id, connection in list(self.active_connections.items()):
            try:
                await connection.close()
            except Exception as e:
                logger.error(f"Error closing {client_id}: {e}")
        self.active_connections.clear()
        self.connection_groups.clear()
        logger.info("All WebSocket connections closed")
    
    def get_connection_count(self) -> int:
        """Get number of active connections"""
        return len(self.active_connections)
    
    def get_group_members(self, group: str) -> List[str]:
        """Get members of a specific group"""
        return self.connection_groups.get(group, [])

# Global WebSocket manager instance
websocket_manager = WebSocketManager()