from django.urls import path
from . import views

app_name = 'administrator'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
]