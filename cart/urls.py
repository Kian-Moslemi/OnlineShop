from django.urls import path
from . import views

app_name = 'cart'

urlpatterns = [
    path('add/<int:product_id>/',views.CartAddView.as_view(),name='add_cart'),
    path('remove/',views.CartDeleteView.as_view(),name='remove_cart'),
    path('remove/<int:product_id>/',views.CartDeleteItemView.as_view(),name='remove_item'),
    path('update/<int:product_id>/',views.CartUpdateView.as_view(),name='update_cart'),
    path('',views.CartDetailView.as_view(),name='cart_detail'),
]
