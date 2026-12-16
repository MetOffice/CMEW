#!/usr/bin/env python
# (C) Crown Copyright 2022-2026, Met Office.
# The LICENSE.md file contains full licensing details.
"""
Create and send an email to indicate success of the CMEW workflow
"""

from email.mime.text import MIMEText
import pwd
import os
from smtplib import SMTP


def get_user_address():
    """Obtain users email address from pwd database"""
    username = os.environ.get("USER")
    if username:
        user = pwd.getpwnam(username)
    else:
        user = pwd.getpwuid(os.getuid())
    return f'"{user.pw_gecos}" <{user.pw_name}>'


def get_message(title, url):
    message = [
        title,
        (
            "\nCongratulations, your CMEW workflow has"
            " succeeded and it's output is located at:\n"
        ),
        str(url),
    ]
    return "\n".join(message)


def create_email(subject, message, address):
    """Create email message using MIMEText"""
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = address
    msg["To"] = address
    return msg


def send_msg(msg):
    smtp1 = SMTP("localhost")
    smtp1.send_message(msg)
    smtp1.quit()


def send_email(title, url):

    # Creating details
    user_addr = get_user_address()
    subject = f"[CMEW] {title}"
    message = get_message(title, url)

    # Create and send the email message
    send_msg(create_email(subject, message, user_addr))


if __name__ == "__main__":
    print(get_message("title", "url"))
