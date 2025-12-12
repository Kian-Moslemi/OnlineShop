from django.shortcuts import render,redirect
from django.views.generic.base import View
from cart.cart import Cart
from shop.models import Product

class CartAddView(View):
    def post(self,request,product_id):
        cart = Cart(request)
        cart.add_cart(product_id)
        return redirect('shop:home')


class CartUpdateView(View):
    def post(self,request,product_id):
        cart = Cart(request)
        quantity = int(request.POST.get('quantity',1))
        cart.update_cart(product_id,quantity)
        return redirect('cart:cart_detail')
    

class CartDeleteItemView(View):
    def post(self,request,product_id):
        cart = Cart(request)
        cart.delete_item_from_cart(product_id)
        return redirect('cart:cart_detail')

class CartDeleteView(View):
    def post(self,request):
        cart = Cart(request)
        cart.delete_cart()
        return redirect('cart:cart_detail')

class CartDetailView(View):
    def get(self,request):
        cart = Cart(request)
        discounts = 0
        products = []
        for product_id , quantity in cart.cart.items():
            try:
                product = Product.objects.get(id=product_id)
                products.append({
                    'product':product,
                    'quantity':quantity,
                    'total_price':product.get_final_price() * quantity
                })
                if product.has_discount:
                    if product.discount_fixed:
                        discounts += product.active_discount.value * quantity
                    else:
                        discounts += ((product.price * product.active_discount.value) / 100) * quantity
            except product.DoesNotExist:
                pass

        total = sum(item['total_price'] for item in products)
        send_cost = 30000
        total_cost = total + send_cost
        
        return render(request,'cart_detail.html',{'products':products,'total':total,'total_cost':total_cost,'discounts':discounts})


