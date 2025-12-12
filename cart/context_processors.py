from .cart import Cart

def cart(request):
    return {'cart':Cart(request)}

def cart_count(request):
    return {'cart_count':len(Cart(request).cart)}
    
