import unittest
from unittest.mock import MagicMock
from core.connection_pool import ConnectionPool

class TestConnectionPool(unittest.TestCase):
    def test_get_connection(self):
        pool = ConnectionPool(10, 'http')
        mock_connection = MagicMock()
        pool.pool = [mock_connection]
        self.assertEqual(pool.get_connection(1), mock_connection)

    def test_add_connection(self):
        pool = ConnectionPool(10, 'http')
        mock_connection = MagicMock()
        pool.add_connection(mock_connection)
        self.assertIn(mock_connection, pool.pool)

    def test_remove_connection(self):
        pool = ConnectionPool(10, 'http')
        mock_connection = MagicMock()
        pool.pool = [mock_connection]
        pool.remove_connection(mock_connection)
        self.assertNotIn(mock_connection, pool.pool)

if __name__ == '__main__':
    unittest.main()