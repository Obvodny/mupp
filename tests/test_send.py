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

    def setUp(self):
        patcher_smtp_class = patch('smtplib.SMTP')
        self.mock_smtp_class = patcher_smtp_class.start()
        self.mock_server = self.mock_smtp_class.return_value
        self.mock_server.__enter__.return_value = self.mock_server
        self.addCleanup(patcher_smtp_class.stop)

    def test_send_with_login(self):

        message = email.message.EmailMessage()

        mupp.send.send_via_smtp(
            message=message,
            host='smtp.example.com',
            login=True,
            user='alice',
            password='mocked_password',
        )

        self.mock_smtp_class.assert_called_once_with('smtp.example.com')

        self.mock_server.login.assert_called_once_with(
            'alice', 'mocked_password'
        )
        self.mock_server.send_message.assert_called_once_with(message)

    def test_send_with_no_login(self):

        message = email.message.EmailMessage()

        mupp.send.send_via_smtp(
            message=message,
            host='smtp.example.com',
            login=False,
            user='alice',
            password='',
        )

        self.mock_smtp_class.assert_called_once_with('smtp.example.com')

        self.mock_server.login.assert_not_called()
        self.mock_server.send_message.assert_called_once_with(message)

