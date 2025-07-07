from __future__ import absolute_import, unicode_literals  
import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'AsyncMailer.settings')


app = Celery('AsyncMailer')

app.config_from_object('django.conf:settings', namespace='CELERY')


app.autodiscover_tasks()


@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
    
    
    
from celery.schedules import crontab

app.conf.beat_schedule = {
    'send-sample-mail-every-10-seconds': {
        'task': 'emailapp.tasks.send_welcome_email_to_admin',
        'schedule': 10.0, 
        'args': ('jamalosm.uniq@gmail.com',)
    },
}

