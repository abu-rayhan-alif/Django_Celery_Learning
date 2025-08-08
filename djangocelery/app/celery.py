import os
from time import sleep

from celery import Celery,shared_task

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangocelery.settings')

app = Celery('djangocelery')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
# - namespace='CELERY' means all celery-related configuration keys
#   should have a `CELERY_` prefix.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps.
app.autodiscover_tasks()

@app.task
def add(x, y):
    return x + y

# @app.task(bind=True, ignore_result=True)
# def debug_task(self):
#     print(f'Request: {self.request!r}')


@app.task(name="addition_task")
def add(x, y):
    sleep(10)
    return x + y

#method 2 clear chase beat secdule
app.conf.beat_schedule = {
'every-10-seconds':{
    'task' : 'app.tasks.clear_session_cache',
        'schedule': 10,
        'args': ('11111'),
}
}