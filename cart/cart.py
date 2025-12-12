class Cart:
    def __init__(self,request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart


    def add_cart(self,product_id):
        product_id = str(product_id)
        cart = self.cart
        if product_id in cart:
            cart[product_id] += 1
        else:
            cart[product_id] = 1 
    
        self.session.modified = True

    def update_cart(self,product_id,quantity):
        product_id = str(product_id)
        cart = self.cart
        if product_id in cart:
            cart[product_id] = quantity 
        else:
            cart[product_id] = quantity

        self.session.modified = True
        
        
    def delete_item_from_cart(self,product_id):
        product_id = str(product_id)
        cart = self.cart
        if product_id in cart:
            del self.session['cart'][product_id]

        self.session.modified = True

    def delete_cart(self):
        if 'cart' in self.session:
            del self.session['cart']
        self.session.modified = True
