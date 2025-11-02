from django.urls import path
from . import views


urlpatterns = [
    path("", views.email_home_view, name="email_home"),
    path("send", views.SendEmailView.as_view(), name="send_email_view")
]
