from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacto/', views.contacto, name='contacto'),
    path('product-list/', views.product_list, name='product-list'),
    path('error-401/', views.error_401, name='401'),
]
