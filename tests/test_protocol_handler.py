import unittest
from core.protocol_handler import ProtocolHandler

class TestProtocolHandler(unittest.TestCase):
    def test_handle_request(self):
        handler = ProtocolHandler('http')
        request = b'GET / HTTP/1.1
Host: example.com

'
        response = handler.handle_request(request)
        self.assertIn(b'Hello, World!', response)

if __name__ == '__main__':
    unittest.main()