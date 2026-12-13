import unittest
from unittest.mock import patch, MagicMock
from core.server import start_server

class TestServer(unittest.TestCase):
    @patch('core.server.EventLoop')
    @patch('core.server.ConnectionPool')
    @patch('core.server.ProtocolHandler')
    @patch('core.server.asyncio')
    def test_start_server(self, mock_asyncio, mock_protocol_handler, mock_connection_pool, mock_event_loop):
        mock_asyncio.run.return_value = None
        start_server('127.0.0.1', 8080, 10, 'http')
        mock_asyncio.run.assert_called_once_with(mock_event_loop.start())

if __name__ == '__main__':
    unittest.main()