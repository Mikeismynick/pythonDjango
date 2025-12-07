from django.http import JsonResponse
from django.shortcuts import render


# Create your views here.

def index(request):
    return render(request, "index.html")

def news(request):
    return render(request, "news.html")

def getNews(request):
    data = [
        {"text": "Hello world"},
        {"text": "Hi there"},
        {"text": "Greetings"},
    ]
    return JsonResponse(data, safe=False)