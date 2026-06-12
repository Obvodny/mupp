# Mupp is a command line email client based on Python.
# Copyright (C) 2026  Obvodny
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

import argparse
import getpass
import importlib.metadata

import mupp.send


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="mupp",
        description="Send emails from command line.",
        epilog="example: mupp -f alice@example.com -t bob@example.com "
        '--host smtp.example.com --subject Hello --content "Hi Bob"',
    )
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=importlib.metadata.version("mupp"),
    )
    parser.add_argument(
        "-f",
        "--from",
        dest="from_address",
        required=True,
        metavar="ADDRESS",
        help="Sender email address (e.g. alice@example.com).",
    )
    parser.add_argument(
        "-t",
        "--to",
        dest="to_address",
        required=True,
        metavar="ADDRESS",
        help="Recipient email address (e.g. bob@example.com).",
    )

    parser.add_argument(
        "--host",
        required=True,
        help="SMTP server hostname or IP address (e.g. smtp.example.com).",
    )
    parser.add_argument(
        "--port",
        default=0,
        type=int,
        help="SMTP server port. 0 means use the OS default port. (default: 0)",
    )
    parser.add_argument(
        "--security",
        choices=["ssl", "starttls", "none"],
        default="ssl",
        help="Connection security mode. "
        "'ssl' use SSL/TLS on connect; "
        "'starttls' upgrades a plain connection via STARTTLS; "
        "'none' uses a plain unencrypted connection. "
        "(default: ssl)",
    )
    parser.add_argument(
        "--login",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Authenticate with the SMTP server. "
        "Use --no-login to skip authentication. (default: --login)",
    )
    parser.add_argument(
        "--user",
        default="",
        help="Username for SMTP authentication. "
        "Defaults to the local part of --from-address (before @).",
    )
    parser.add_argument("--subject", default="", help="Email subject line.")
    parser.add_argument("--content", default="", help="Email body content.")

    args = parser.parse_args()

    ssl = True
    starttls = False
    if args.security == "starttls":
        ssl = False
        starttls = True
    elif args.security == "none":
        ssl = False
        starttls = False

    if not args.user:
        args.user = args.from_address.split("@")[0]

    message = mupp.send.build_message(
        from_address=args.from_address,
        to_address=args.to_address,
        subject=args.subject,
        content=args.content,
    )

    password = getpass.getpass(prompt="Enter your password: ")

    mupp.send.send_via_smtp(
        message=message,
        host=args.host,
        port=args.port,
        ssl=ssl,
        starttls=starttls,
        login=args.login,
        user=args.user,
        password=password,
    )

    return 0
