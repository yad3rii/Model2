from django.urls import path
from . import views

urlpatterns = [
    #path('', views.seed, name='seed'),
    path('print/', views.get_all_products, name='print_products'),
]


from django.urls import path
from . import views

urlpatterns = [
    path('print/', views.get_all_products, name='print_products'),
    path('water-order/', views.water_order_create, name='water_order_create'),
    path('water-orders/', views.water_order_list, name='water_order_list'),
]