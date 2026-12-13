class ProtocolHandler:
    def __init__(self, protocol_type):
        self.protocol_type = protocol_type

    async def handle_request(self, request):
        if self.protocol_type == 'http':
            return await self.handle_http_request(request)
        else:
            raise ValueError(f'Unsupported protocol: {self.protocol_type}')

    async def handle_http_request(self, request):
        # Example: Simple GET request handler
        response = f'HTTP/1.1 200 OK
Content-Type: text/plain

Hello, World!'
        return response
