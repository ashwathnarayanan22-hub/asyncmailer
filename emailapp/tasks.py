
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_welcome_email_to_admin(emaill):
    subject = f'🆕 New Customer Registered:'
    message = f'Customer Name:Customer Email:'

    send_mail(
        subject,
        message,
        'jamalosm.uniq@gmail.com',
        ['jamaosm.uniq@gmail.com'],
        fail_silently=False,
    )
    return "Mail sent"

