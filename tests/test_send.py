import unittest
import smtplib
from unittest.mock import patch, MagicMock

import mupp.send

class TestSend(unittest.TestCase):

    @patch('mupp.send.getpass.getpass', return_value='mocked_password')
    @patch('mupp.send.smtplib.SMTP')
    def test_send_with_login(self, mock_smtp_class, mock_getpass):
        mock_server = mock_smtp_class.return_value
        mock_server.__enter__.return_value = mock_server

        mupp.send.send(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob!',
            host='smtp.example.com',
            login=True,
            user='alice',
        )

        mock_smtp_class.assert_called_once_with('smtp.example.com')

        mock_getpass.assert_called_once_with(prompt="Enter your password: ")

        mock_server.login.assert_called_once_with('alice', 'mocked_password')

        mock_server.send_message.assert_called_once()
        sent_msg = mock_server.send_message.call_args[0][0]
        self.assertEqual(sent_msg['Subject'], 'Hello')
        self.assertEqual(sent_msg['From'], 'alice@example.com')
        self.assertEqual(sent_msg['To'], 'bob@example.com')

    @patch('mupp.send.getpass.getpass', return_value='mocked_password')
    @patch('mupp.send.smtplib.SMTP')
    def test_send_with_no_login(self, mock_smtp_class, mock_getpass):
        mock_server = mock_smtp_class.return_value
        mock_server.__enter__.return_value = mock_server

        mupp.send.send(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob!',
            host='smtp.example.com',
            login=False,
            user='alice',
        )

        mock_smtp_class.assert_called_once_with('smtp.example.com')

        mock_getpass.assert_not_called()
        mock_server.login.assert_not_called()

        mock_server.send_message.assert_called_once()
        sent_msg = mock_server.send_message.call_args[0][0]
        self.assertEqual(sent_msg['Subject'], 'Hello')
        self.assertEqual(sent_msg['From'], 'alice@example.com')
        self.assertEqual(sent_msg['To'], 'bob@example.com')

