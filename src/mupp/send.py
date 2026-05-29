import email
import getpass
import smtplib

def send(
        from_address: str,
        to_address: str,
        subject: str,
        content: str,
        host: str, 
        login: bool,
        user: str,
    ) -> None:

    message = email.message.EmailMessage()
    message.set_content(content)

    message['Subject'] = subject
    message['From'] = from_address
    message['to'] = to_address

    server = smtplib.SMTP(host)
    if login:
        password = getpass.getpass(prompt='Enter your password: ')
        server.login(user, password)

    server.send_message(message)

if __name__ == '__main__':
    import argparse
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
