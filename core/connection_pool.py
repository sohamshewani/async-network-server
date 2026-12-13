import asyncio
from .protocol_handler import ProtocolHandler

class ConnectionPool:
    def __init__(self, max_connections, protocol_type):
        self.max_connections = max_connections
        self.protocol_type = protocol_type
        self.pool = []
        self.active_connections = 0

    def get_connection(self, fd):
        for connection in self.pool:
            if connection.fd == fd:
                return connection
        return None

    def add_connection(self, connection):
        self.pool.append(connection)
        self.active_connections += 1
        if self.active_connections > self.max_connections:
            raise ValueError('Connection pool is full')

    def remove_connection(self, connection):
        self.pool.remove(connection)
        self.active_connections -= 1
        connection.close()
