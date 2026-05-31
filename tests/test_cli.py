import unittest
from unittest.mock import patch, MagicMock

import mupp.cli

class TestMain(unittest.TestCase):

    @patch('mupp.cli.send')
    def test_full_args(self, mock_send):
        test_args = [
            'mupp',
            '-f', 'alice@example.com',
            '-t', 'bob@example.com',
            '--subject', 'Hello',
            '--content', 'Hi Bob',
            '--host', 'smtp.example.com',
            '--login',
            '--user', 'alice',
        ]
        with patch('sys.argv', test_args):
            result = mupp.cli.main()

        mock_send.assert_called_once_with(
            'alice@example.com',
            'bob@example.com',
            'Hello',
            'Hi Bob',
            'smtp.example.com',
            True,
            'alice',
        )

        self.assertEqual(result, 0)

    @patch('mupp.cli.send')
    def test_basic_args(self, mock_send):
        test_args = [
            'mupp',
            '-f', 'alice@example.com',
            '-t', 'bob@example.com',
            '--subject', 'Hello',
            '--content', 'Hi Bob',
            '--host', 'smtp.example.com',
        ]
        with patch('sys.argv', test_args):
            result = mupp.cli.main()

        mock_send.assert_called_once_with(
            'alice@example.com',
            'bob@example.com',
            'Hello',
            'Hi Bob',
            'smtp.example.com',
            True,
            'alice',
        )

        self.assertEqual(result, 0)

    @patch('mupp.cli.send')
    def test_minimal_args(self, mock_send):
        test_args = [
            'mupp',
            '-f', 'alice@example.com',
            '-t', 'bob@example.com',
            '--host', 'smtp.example.com',
        ]
        with patch('sys.argv', test_args):
            result = mupp.cli.main()

        mock_send.assert_called_once_with(
            'alice@example.com',
            'bob@example.com',
            '',
            '',
            'smtp.example.com',
            True,
            'alice',
        )

        self.assertEqual(result, 0)

    @patch('mupp.cli.send')
    def test_basic_args_no_login(self, mock_send):
        test_args = [
            'mupp',
            '-f', 'alice@example.com',
            '-t', 'bob@example.com',
            '--subject', 'Hello',
            '--content', 'Hi Bob',
            '--host', 'smtp.example.com',
            '--no-login',
        ]
        with patch('sys.argv', test_args):
            result = mupp.cli.main()

        mock_send.assert_called_once_with(
            'alice@example.com',
            'bob@example.com',
            'Hello',
            'Hi Bob',
            'smtp.example.com',
            False,
            'alice',
        )

        self.assertEqual(result, 0)


