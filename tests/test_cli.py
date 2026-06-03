import unittest
from unittest.mock import patch, MagicMock

import email

import mupp.cli

class TestMainNonIncr(unittest.TestCase)::w

    @patch('mupp.send.build_message')
    @patch('mupp.cli.getpass.getpass', return_value='mock_password')
    @patch('mupp.send.send_via_smtp')
    def test_basic_args(self, mock_send, mock_getpass, mock_build):
        message = email.message.EmailMessage()
        mock_build.return_value = message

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

        mock_build.assert_called_once_with(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob',
        )

        mock_getpass.assert_called_once_with(
            prompt='Enter your password: ',
        )

        mock_send.assert_called_once_with(
            message=message,
            host='smtp.example.com',
            login=True,
            user='alice',
            password='mock_password',
        )

        self.assertEqual(result, 0)

    @patch('mupp.send.build_message')
    @patch('mupp.cli.getpass.getpass', return_value='mock_password')
    @patch('mupp.send.send_via_smtp')
    def test_basic_args_no_login(self, mock_send, mock_getpass, mock_build):
        message = email.message.EmailMessage()
        mock_build.return_value = message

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

        mock_build.assert_called_once_with(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob',
        )

        mock_getpass.assert_called_once_with(
            prompt='Enter your password: ',
        )

        mock_send.assert_called_once_with(
            message=message,
            host='smtp.example.com',
            login=False,
            user='alice',
            password='mock_password',
        )

        self.assertEqual(result, 0)


    @patch('mupp.send.build_message')
    @patch('mupp.cli.getpass.getpass', return_value='mock_password')
    @patch('mupp.send.send_via_smtp')
    def test_full_args(self, mock_send, mock_getpass, mock_build):
        message = email.message.EmailMessage()
        mock_build.return_value = message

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

        mock_build.assert_called_once_with(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob',
        )

        mock_getpass.assert_called_once_with(
            prompt='Enter your password: ',
        )

        mock_send.assert_called_once_with(
            message=message,
            host='smtp.example.com',
            login=True,
            user='alice',
            password='mock_password',
        )

        self.assertEqual(result, 0)

    @patch('mupp.send.build_message')
    @patch('mupp.cli.getpass.getpass', return_value='mock_password')
    @patch('mupp.send.send_via_smtp')
    def test_minimal_args(self, mock_send, mock_getpass, mock_build):
        message = email.message.EmailMessage()
        mock_build.return_value = message

        test_args = [
            'mupp',
            '-f', 'alice@example.com',
            '-t', 'bob@example.com',
            '--host', 'smtp.example.com',
        ]
        with patch('sys.argv', test_args):
            result = mupp.cli.main()

        mock_build.assert_called_once_with(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='',
            content='',
        )

        mock_getpass.assert_called_once_with(
            prompt='Enter your password: ',
        )

        mock_send.assert_called_once_with(
            message=message,
            host='smtp.example.com',
            login=True,
            user='alice',
            password='mock_password',
        )

        self.assertEqual(result, 0)

