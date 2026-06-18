from django.urls import path, include

urlpatterns = [
    path("", include("bird_app.urls")),
]
