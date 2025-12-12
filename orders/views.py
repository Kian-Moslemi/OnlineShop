from django.shortcuts import render,get_object_or_404
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Orders,OrderItem
from .forms import OrderForm
from cart.cart import Cart
from shop.models import Product

class OrderDetailView(CreateView,LoginRequiredMixin):
    template_name = 'order_detail.html'
    model = Orders
    form_class = OrderForm
    success_url = reverse_lazy('shop:home')

    def get_context_data(self,**kwargs):
        context = super().get_context_data(**kwargs)

        cart = Cart(self.request)
        total = 0
        for product_id , quantity in cart.cart.items():
            try:
                product = get_object_or_404(Product,id=product_id)
                total += product.get_final_price() * quantity
            except product.DoesNotExist:
                pass
        send_cost = 30000
        total_cost = total + send_cost

        context['total'] = total
        context['total_cost'] = total_cost
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        order = form.save()
        cart = Cart(self.request)
        for product_id , quantity in cart.cart.items():
            product = get_object_or_404(Product,id=product_id)
            OrderItem.objects.create(
                order = order,
                product = product,
                quantity = quantity,
                price = product.get_final_price()
            )
        cart.delete_cart()
        return super().form_valid(form)
    