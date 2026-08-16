from django.urls import path
from .views import  *

urlpatterns = [
    path('', home_profile, name='main'),
    path('<slug:slug>/', public_profile, name='public_profile'),
]