from django.urls import path
from . import views


urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('verify/<int:pk>/', views.verify_email, name='verify'),
    path('resend/<int:pk>/', views.resend_code, name='resend_code'),
]