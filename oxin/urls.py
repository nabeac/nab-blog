from django.urls import path
from .views import home

app_name = 'oxin'

urlpatterns = [
    path("", home, name="home")
]