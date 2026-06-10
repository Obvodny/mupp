import unittest
from unittest.mock import patch

import email

import mupp.cli


class TestMainNonIncr(unittest.TestCase):
    def setUp(self):
        patcher_build_message = patch("mupp.send.build_message")
        self.message = email.message.EmailMessage()
        self.mock_build_message = patcher_build_message.start()
        self.mock_build_message.return_value = self.message
        self.addCleanup(patcher_build_message.stop)

        patcher_getpass = patch("getpass.getpass")
        self.mock_getpass = patcher_getpass.start()
        self.mock_getpass.return_value = "mocked_password"
        self.addCleanup(patcher_getpass.stop)

        patcher_send_via_smtp = patch("mupp.send.send_via_smtp")
        self.mock_send_via_smtp = patcher_send_via_smtp.start()
        self.addCleanup(patcher_send_via_smtp.stop)

    def test_basic_args(self):
        test_args = [
            "mupp",
            "-f",
            "alice@example.com",
            "-t",
            "bob@example.com",
            "--subject",
            "Hello",
            "--content",
            "Hi Bob",
            "--host",
            "smtp.example.com",
        ]
        with patch("sys.argv", test_args):
            result = mupp.cli.main()

        self.mock_build_message.assert_called_once_with(
            from_address="alice@example.com",
            to_address="bob@example.com",
            subject="Hello",
            content="Hi Bob",
        )

        self.mock_getpass.assert_called_once_with(
            prompt="Enter your password: ",
        )

        self.mock_send_via_smtp.assert_called_once_with(
            message=self.message,
            host="smtp.example.com",
            port=0,
            ssl=True,
            starttls=False,
            login=True,
            user="alice",
            password="mocked_password",
        )

        self.assertEqual(result, 0)

    def test_basic_args_starttls(self):
        test_args = [
            "mupp",
            "-f",
            "alice@example.com",
            "-t",
            "bob@example.com",
            "--subject",
            "Hello",
            "--content",
            "Hi Bob",
            "--host",
            "smtp.example.com",
            "--security",
            "starttls",
        ]
        with patch("sys.argv", test_args):
            result = mupp.cli.main()

        self.mock_build_message.assert_called_once_with(
            from_address="alice@example.com",
            to_address="bob@example.com",
            subject="Hello",
            content="Hi Bob",
        )

        self.mock_getpass.assert_called_once_with(
            prompt="Enter your password: ",
        )

        self.mock_send_via_smtp.assert_called_once_with(
            message=self.message,
            host="smtp.example.com",
            port=0,
            ssl=False,
            starttls=True,
            login=True,
            user="alice",
            password="mocked_password",
        )

        self.assertEqual(result, 0)

    def test_full_args(self):
        test_args = [
            "mupp",
            "-f",
            "alice@example.com",
            "-t",
            "bob@example.com",
            "--subject",
            "Hello",
            "--content",
            "Hi Bob",
            "--host",
            "smtp.example.com",
            "--port",
            "465",
            "--security",
            "ssl",
            "--login",
            "--user",
            "alice",
        ]
        with patch("sys.argv", test_args):
            result = mupp.cli.main()

        self.mock_build_message.assert_called_once_with(
            from_address="alice@example.com",
            to_address="bob@example.com",
            subject="Hello",
            content="Hi Bob",
        )

        self.mock_getpass.assert_called_once_with(
            prompt="Enter your password: ",
        )

        self.mock_send_via_smtp.assert_called_once_with(
            message=self.message,
            host="smtp.example.com",
            port=465,
            ssl=True,
            starttls=False,
            login=True,
            user="alice",
            password="mocked_password",
        )

        self.assertEqual(result, 0)

    def test_full_args_not_default(self):
        test_args = [
            "mupp",
            "-f",
            "alice@example.com",
            "-t",
            "bob@example.com",
            "--subject",
            "Hello",
            "--content",
            "Hi Bob",
            "--host",
            "smtp.example.com",
            "--port",
            "465",
            "--security",
            "none",
            "--no-login",
            "--user",
            "cindy",
        ]
        with patch("sys.argv", test_args):
            result = mupp.cli.main()

        self.mock_build_message.assert_called_once_with(
            from_address="alice@example.com",
            to_address="bob@example.com",
            subject="Hello",
            content="Hi Bob",
        )

        self.mock_getpass.assert_called_once_with(
            prompt="Enter your password: ",
        )

        self.mock_send_via_smtp.assert_called_once_with(
            message=self.message,
            host="smtp.example.com",
            port=465,
            ssl=False,
            starttls=False,
            login=False,
            user="cindy",
            password="mocked_password",
        )

        self.assertEqual(result, 0)

    def test_minimal_args(self):
        test_args = [
            "mupp",
            "-f",
            "alice@example.com",
            "-t",
            "bob@example.com",
            "--host",
            "smtp.example.com",
        ]
        with patch("sys.argv", test_args):
            result = mupp.cli.main()

        self.mock_build_message.assert_called_once_with(
            from_address="alice@example.com",
            to_address="bob@example.com",
            subject="",
            content="",
        )

        self.mock_getpass.assert_called_once_with(
            prompt="Enter your password: ",
        )

        self.mock_send_via_smtp.assert_called_once_with(
            message=self.message,
            port=0,
            host="smtp.example.com",
            ssl=True,
            starttls=False,
            login=True,
            user="alice",
            password="mocked_password",
        )

        self.assertEqual(result, 0)
