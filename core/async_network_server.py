import asyncio
from core.server import AsyncServer
from protocols.http.handler import HTTPRequestHandler


if __name__ == '__main__':
    handler = HTTPRequestHandler()
    server = AsyncServer('127.0.0.1', 8000, handler)
    server.start()
    asyncio.get_event_loop().run_forever()
