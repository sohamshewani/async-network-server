import unittest
from unittest.mock import patch, MagicMock
from core.event_loop import EventLoop

class TestEventLoop(unittest.TestCase):
    @patch('core.event_loop.os.name', 'posix')
    @patch('core.event_loop.os.epoll')
    def test_create_epoll(self, mock_epoll):
        event_loop = EventLoop(10, 'http')
        self.assertIsInstance(event_loop.epoll, mock_epoll)

    @patch('core.event_loop.os.name', 'posix')
    @patch('core.event_loop.os.epoll')
    def test_event_loop(self, mock_epoll):
        event_loop = EventLoop(10, 'http')
        event_loop.epoll.poll.return_value = [(0, 0)]
        event_loop.handle_events()
        event_loop.epoll.poll.assert_called()

if __name__ == '__main__':
    unittest.main()