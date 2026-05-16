from django.urls import path
from . import views

urlpatterns = [
    #path('', views.seed, name='seed'),
    path('print/', views.get_all_products, name='print_products'),
]