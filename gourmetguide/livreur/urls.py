from django.urls import path
from . import views

app_name = 'livreur'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
]