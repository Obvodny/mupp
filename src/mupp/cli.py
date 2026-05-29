# Mupp is a command line email client based on Python.
# Copyright (C) 2026  <name of author>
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
        description='A simple script to send e-mail for you.',
    )
    parser.add_argument('-f', '--from-address', default='', required=True)
    parser.add_argument('-t', '--to-address', default='', required=True)

    parser.add_argument('--host', default='')
    parser.add_argument('--login', dest='login', action='store_true')
    parser.add_argument('--no-login', dest='login', action='store_false')
    parser.set_defaults(login=True)
    parser.add_argument('--user', default='')

    parser.add_argument('--subject', default='')
    parser.add_argument('--content', default='')

    args = parser.parse_args()

    if not args.host:
        args.host = args.from_address.split('@')[-1]

    if not args.user:
        args.user = args.from_address.split('@')[0]

    send(args.from_address, args.to_address, args.subject, args.content,
         args.host, args.login, args.user)

    return 0

