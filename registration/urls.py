from django.urls import path
from .views import login_view, registration_view, perfil_view, logout_view

urlpatterns = [
    path('login/', login_view, name='login'),
    path('register/', registration_view, name='register'),
    path('perfil/', perfil_view, name='perfil'),
    path('logout/', logout_view, name='logout'),
]
