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

import email
import smtplib


def build_message(
        from_address: str,
        to_address: str,
        subject: str = '',
        content: str = '',
    ) -> email.message.EmailMessage:
 
    message = email.message.EmailMessage()
    message.set_content(content)

    message['Subject'] = subject
    message['From'] = from_address
    message['To'] = to_address

    return message


def send_via_smtp(
        message: email.message.EmailMessage,
        host: str, 
        port: int = 0,
        ssl: bool = True,
        starttls: bool = False,
        login: bool = False,
        user: str = '',
        password: str = '',
    ) -> None:

    if ssl:
        with smtplib.SMTP_SSL(host, port) as server:
            if login:
                server.login(user, password)
            server.send_message(message)
    else:
        with smtplib.SMTP(host, port) as server:
            if starttls:
                server.starttls()
            if login:
                server.login(user, password)
            server.send_message(message)

