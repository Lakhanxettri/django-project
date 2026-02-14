from django.urls import path
from .views import loginAPIview
urlpatterns = [
    path('',loginAPIview.as_view())
]