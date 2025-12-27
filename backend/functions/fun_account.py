import random
import threading
from django.core.mail import EmailMessage
from config import settings

class EmailThread(threading.Thread):
    def __init__(self, subject, html_content, recipient_list, sender):
        self.subject = subject
        self.recipient_list = recipient_list
        self.html_content = html_content
        self.sender = sender
        threading.Thread.__init__(self)

    def run(self):
        msg = EmailMessage(self.subject, self.html_content,
                           self.sender, self.recipient_list)
        msg.content_subtype = 'html'
        msg.send()


def send_html_email(subject, html_content, recipient_list, sender):
    EmailThread(subject, html_content, recipient_list, sender).start()


def send_confirmation_code(email):
    confirmation_code = random.randint(100000, 999999)
    send_html_email('Confirm your email', str(confirmation_code),
                    [email], settings.EMAIL_HOST_USER)
    print("send_confirmation_code", confirmation_code)
    return confirmation_code