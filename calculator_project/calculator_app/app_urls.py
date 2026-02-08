from django.urls import path
from .views import calculator_view, add_view, subtract_view, multiply_view, divide_view

urlpatterns = [
    path('', calculator_view, name="calculator"),
    path('abc/', calculator_view, name="calculator"),
    path('add/', add_view, name='add'), 
    path('subtract/', subtract_view, name='subtract'),
    path('multiply/', multiply_view, name='multiply'),
    path('divide/', divide_view, name='divide'),

]
