from django.shortcuts import render


def home(request):
    return render(request, "bird_app/home.html")
