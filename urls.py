from django.urls import path
from . import views
from .views import shop, add_to_cart, minus_cart,contract

urlpatterns = [
    path('', views.home, name='home'),
    path('inverter/', views.inverter, name='inverter'),

    path('shop/', shop,name='shop'),
    path('add/<int:id>/', add_to_cart,name='add_to_cart'),
    path('minus/<int:id>/', minus_cart),
    path('contract/', contract, name='contact'),
    #path('order/', place_order,name='place_order'),
]




