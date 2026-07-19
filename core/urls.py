from django.urls import path
from . import views

urlpatterns = [
    path('landing/', views.landing_view, name='landing'),
    path('search/', views.search_view, name='search'),
    path('privacy/', views.privacy_policy_view, name='privacy_policy'),
    path('terms/', views.terms_of_service_view, name='terms_of_service'),
    path('cookies/', views.cookie_policy_view, name='cookie_policy'),
]
