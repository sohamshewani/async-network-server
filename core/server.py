import asyncio
from .event_loop import EventLoop
from .connection_pool import ConnectionPool
from .protocol_handler import ProtocolHandler

async def start_server(host, port, max_connections, protocol_type):
    event_loop = EventLoop(max_connections, protocol_type)
    connection_pool = ConnectionPool(max_connections, protocol_type)
    protocol_handler = ProtocolHandler(protocol_type)

    async def handle_client(reader, writer):
        fd = writer.transport.get_extra_info('socket').fileno()
        connection = connection_pool.get_connection(fd)
        if not connection:
            connection = connection_pool.add_connection(fd)

        while True:
            event = event_loop.get_task(connection)
            if event:
                if 'read' in event:
                    request = await reader.read(1024)
                    if not request:
                        break
                    response = await protocol_handler.handle_request(request)
                    writer.write(response.encode())
                    await writer.drain()
                if 'write' in event:
                    await asyncio.sleep(0.1)  # Simulate some I/O

    asyncio.run(event_loop.start())