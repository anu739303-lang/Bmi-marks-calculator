from django.urls import path
from . import views
urlpatterns = [
    path('', views.marks_tracker, name='marks_tracker'),
]