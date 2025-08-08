from celery import shared_task
from time import sleep

@shared_task
def add(x, y):
    return x - y

@shared_task
def clear_session_cache():
    print(f"Clear session cache : {id}")
    return id

@shared_task
def clear_redis_data(key):
    print(f"Clear session cache : {key}")
    return key