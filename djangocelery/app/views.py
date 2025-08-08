from celery.result import AsyncResult
from django.shortcuts import render
from .celery import add
from .tasks import *
# Create your views here.

# #enqueue task using delay()
# def index(request):
#     print("Result")
#     result=add.delay(10, 20)
#     print("Done index", result)
#     return render(request, 'index.html')

#enqueue task using apply_async()
def index(request):
    print("Result")
    # result=add.apply_async(args=(10,20))
    #
    # print("Done index 1", result)
    # print("Done index  ready", result.ready())
    # print("Done index 1", result.successful())
    # print("Done index 1", result.failed())
    # result = add.apply_async(args=(1, 2))
    # print("Done index 2 ", result)
    return render(request, 'index.html')
def about(request):
    print("Result")
    return render(request, 'about.html')

def contact(request):
    print("Result")
    return render(request, 'contact.html')

def check(request,task_id):
    result=AsyncResult(task_id)
    print("Result")
    print("Done index id", result)
    print("Done index  ready", result.ready())
    print("Done index suc", result.successful())
    print("Done index faild", result.failed())
    return render(request, 'check.html')