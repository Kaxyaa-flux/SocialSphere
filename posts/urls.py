from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('post/create/', views.create_post_view, name='create_post'),
    path('post/<int:post_id>/', views.post_detail_view, name='post_detail'),
    path('post/<int:post_id>/edit/', views.edit_post_view, name='edit_post'),
    path('post/<int:post_id>/delete/',
         views.delete_post_view, name='delete_post'),
]
