from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('forecast/weekly/', views.weekly_forecast_view, name='weekly-forecast'),
    path('forecast/monthly/', views.monthly_forecast_view, name='monthly-forecast'),
]
