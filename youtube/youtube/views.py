from django.http import HttpResponse

def index(request):
    return HttpResponse('Welcome to django')


def about(request):
    return HttpResponse('Am Ferdinand and my friend mugagga with prossy at level 7')

def services(request):
    return HttpResponse('This is the services page')

def contact(request):
    return HttpResponse('Contact us from here please')

def videos(request):
    return HttpResponse('Videos page for you')

def user(request, name):
    return HttpResponse('Hello ' + name)