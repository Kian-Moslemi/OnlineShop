from django.urls import path
from . import views

app_name = 'order'

urlpatterns = [
    path('',views.OrderDetailView.as_view(),name='order_detail'),
]
