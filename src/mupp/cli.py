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

from mupp.send import send

def main() -> int:
    parser = argparse.ArgumentParser(
        prog='mupp',
        description='Send emails from command line.',
        epilog='example: mupp -f alice@example.com -t bob@example.com '
               '--host smtp.example.com --subject Hello --content "Hi Bob"',
    )
    parser.add_argument(
        '-f', '--from',
        dest='from_address', required=True, metavar='ADDRESS',
        help='Sender email address (e.g. alice@example.com).',
    )
    parser.add_argument(
        '-t', '--to',
        dest='to_address', required=True, metavar='ADDRESS',
        help='Recipient email address (e.g. bob@example.com).'
    )

    parser.add_argument(
        '--host',
        required=True,
        help='SMTP server hostname or IP (e.g. smtp.example.com).'
    )
    parser.add_argument(
        '--login',
        action=argparse.BooleanOptionalAction, default=True,
        help='Authenticate with the SMTP server. '
             'Use --no-login to skip authentication. (default: --login)',
    )
    parser.add_argument(
        '--user',
        default='',
        help='Username for SMTP authentication. '
             'Defaults to the local part of --from-address (before @).',
    )
    parser.add_argument(
        '--subject',
        default='',
        help='Email subject line.'
    )
    parser.add_argument(
        '--content',
        default='',
        help='Email body content.'
    )

    args = parser.parse_args()

    if not args.user:
        args.user = args.from_address.split('@')[0]

    send(args.from_address, args.to_address, args.subject, args.content,
         args.host, args.login, args.user)

    return 0

