import asyncio
import os
from functools import partial
from collections import defaultdict
from contextlib import suppress

from .connection_pool import ConnectionPool
from .protocol_handler import ProtocolHandler

async def run_event_loop(event_loop):
    await event_loop.run_forever()


class EventLoop:
    def __init__(self, max_connections, protocol_type):
        self.max_connections = max_connections
        self.protocol_type = protocol_type
        self.connection_pool = ConnectionPool(max_connections, protocol_type)
        self.tasks = set()
        self.running = False
        self.ready_connections = defaultdict(list)
        self.epoll = self._create_epoll()

    def _create_epoll(self):
        if os.name == 'posix':
            if hasattr(os, 'epoll'):
                return os.epoll()
            elif hasattr(os, 'kqueue'):
                return os.kqueue()
        raise RuntimeError('Unsupported platform')

    async def handle_events(self):
        while True:
            with suppress(BlockingIOError):
                events = self.epoll.poll()
                for fd, event in events:
                    connection = self.connection_pool.get_connection(fd)
                    if connection:
                        self._handle_connection_events(connection, event)

    def _handle_connection_events(self, connection, event):
        if event & (os.EPOLLIN | os.EPOLLPRI):
            self.ready_connections[connection].append('read')
        if event & os.EPOLLOUT:
            self.ready_connections[connection].append('write')

    async def start(self):
        self.running = True
        self.tasks.add(asyncio.create_task(self.handle_events()))
        self.tasks.add(asyncio.create_task(run_event_loop(self)))

    async def stop(self):
        self.running = False
        for task in self.tasks:
            task.cancel()

    def get_task(self, connection):
        return next(iter(self.ready_connections[connection]), None)
