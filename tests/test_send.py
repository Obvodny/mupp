import unittest
from unittest.mock import patch, MagicMock

import email
import smtplib

import mupp.send

class TestBuildMessage(unittest.TestCase):

    def test_basic(self):
        message = mupp.send.build_message(
            from_address='alice@example.com',
            to_address='bob@example.com',
            subject='Hello',
            content='Hi Bob',
        )
        self.assertEqual(message['Subject'], 'Hello')
        self.assertEqual(message['From'], 'alice@example.com')
        self.assertEqual(message['To'], 'bob@example.com')
        self.assertEqual(message.get_content(), 'Hi Bob\n')


class TestSendViaSmtpNonIncr(unittest.TestCase):

    @patch('mupp.send.smtplib.SMTP')
    def test_send_with_login(self, mock_smtp_class):
        mock_server = mock_smtp_class.return_value
        mock_server.__enter__.return_value = mock_server

        message = email.message.EmailMessage()

        mupp.send.send_via_smtp(
            message=message,
            host='smtp.example.com',
            login=True,
            user='alice',
            password='mocked_password',
        )

        mock_smtp_class.assert_called_once_with('smtp.example.com')

        mock_server.login.assert_called_once_with('alice', 'mocked_password')
        mock_server.send_message.assert_called_once_with(message)

    @patch('mupp.send.smtplib.SMTP')
    def test_send_with_no_login(self, mock_smtp_class):
        mock_server = mock_smtp_class.return_value
        mock_server.__enter__.return_value = mock_server

        message = email.message.EmailMessage()

        mupp.send.send_via_smtp(
            message=message,
            host='smtp.example.com',
            login=False,
            user='alice',
            password='',
        )

        mock_smtp_class.assert_called_once_with('smtp.example.com')

        mock_server.login.assert_not_called()
        mock_server.send_message.assert_called_once_with(message)

