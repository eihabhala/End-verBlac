
from django.urls import path
from . import views

urlpatterns = [
        path('webhook/', views.webhook),
            path('get_signal/', views.get_latest_signal),
]
