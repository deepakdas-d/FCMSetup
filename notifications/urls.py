# notifications/urls.py
from django.urls import path
from .views import save_token, test_notification

urlpatterns = [
    path("save-token/", save_token),
    path("test-notification/", test_notification),
]