import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt


# Create your views here.

def index(request):
    return render(request, "index.html")

def news(request):
    return render(request, "news.html")

def addNewsPage(request):
    return render(request, "add-news.html")

def getNews(request):
    data = [
        {"text": "Hello world"},
        {"text": "Hi there"},
        {"text": "Greetings"},
    ]
    return JsonResponse(data, safe=False)

@csrf_exempt
def postNews(request):
    print("---- Incoming Request ----")
    print("Method:", request.method)
    print("Headers:", request.headers)
    print("Body:", request.body.decode("utf-8"))


    if request.method != "POST":
        return JsonResponse({"error": "http method POST required"}, status=405)

    try:
        body = json.loads(request.body)
        text = body.get("text")
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    if not text:
        return JsonResponse({"error": "Missing field 'text'"}, status=400)

    # Here you can save text to DB, or do something with it

    return JsonResponse({"message": "OK", "received": text}, status=200)
