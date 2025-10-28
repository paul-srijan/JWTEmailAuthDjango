from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/',LogoutView.as_view()),
    path('verify-email/', VerifyEmailView.as_view()),
    path('profile/',ProfileView.as_view()),
    path('', views.home_response_view, name='home')
]

