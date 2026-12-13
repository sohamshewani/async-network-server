from .parser import HTTPRequestParser
from . import ProtocolHandler

class HTTPProtocolHandler(ProtocolHandler):
    def __init__(self):
        super().__init__('http')
        self.parser = HTTPRequestParser()

    async def handle_request(self, request):
        parsed_request = self.parser.parse(request.decode())
        if parsed_request.method == 'GET':
            response = f'HTTP/1.1 200 OK
Content-Type: text/plain

Hello, World!'
        else:
            response = f'HTTP/1.1 405 Method Not Allowed
Content-Type: text/plain

Method Not Allowed'
        return response.encode()
