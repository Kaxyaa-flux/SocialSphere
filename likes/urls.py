from django.urls import path
from . import views

urlpatterns = [
    path('like/toggle/<int:post_id>/',
         views.toggle_like_view, name='toggle_like'),
]
