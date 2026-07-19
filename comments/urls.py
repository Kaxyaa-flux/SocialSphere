from django.urls import path
from . import views

urlpatterns = [
    path('comment/add/<int:post_id>/',
         views.add_comment_view, name='add_comment'),
    path('comment/delete/<int:comment_id>/',
         views.delete_comment_view, name='delete_comment'),
]
