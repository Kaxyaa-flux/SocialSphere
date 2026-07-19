from django.urls import path
from . import views

urlpatterns = [
    path('follow/toggle/<int:user_id>/',
         views.toggle_follow_view, name='toggle_follow'),
]
