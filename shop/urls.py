from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('categories/',views.CategoryTemplateView.as_view(),name='category'),
    path('category/<int:id>',views.CategoryProductsView.as_view(),name='category_products'),
    path('contactus/',views.ContactUsTemplateView.as_view(),name='contact'),
    path('products/',views.ProductsTemplateView.as_view(),name='product'),
    path('discounts/',views.DiscountsTemplateView.as_view(),name='discount'),
    path('search/',views.SearchView.as_view(),name='search'),
    path('',views.HomeTemplateView.as_view(),name='home')
]
