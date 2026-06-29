"""
Session-based cart.
cart = { str(product_id): {'qty': int, 'price': str} }
"""
import json
from decimal import Decimal
from apps.catalog.models import Product

CART_SESSION_KEY = 'cart'


class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if cart is None:
            cart = {}
            self.session[CART_SESSION_KEY] = cart
        self.cart = cart

    def add(self, product, qty=1):
        pid = str(product.id)
        if pid not in self.cart:
            self.cart[pid] = {'qty': 0, 'price': str(product.price)}
        self.cart[pid]['qty'] += qty
        self.save()

    def remove(self, product_id):
        pid = str(product_id)
        if pid in self.cart:
            del self.cart[pid]
            self.save()

    def update_qty(self, product_id, qty):
        pid = str(product_id)
        if pid in self.cart:
            if qty <= 0:
                self.remove(product_id)
            else:
                self.cart[pid]['qty'] = qty
                self.save()

    def save(self):
        self.session.modified = True

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.save()

    def __iter__(self):
        product_ids = list(self.cart.keys())
        products = Product.objects.filter(id__in=product_ids).select_related('category')
        cart_copy = dict(self.cart)
        for product in products:
            pid = str(product.id)
            item = dict(cart_copy[pid])
            item['product'] = product
            item['qty'] = int(item['qty'])
            item['price'] = Decimal(item['price'])
            item['total'] = item['price'] * item['qty']
            yield item

    def __len__(self):
        return sum(int(v['qty']) for v in self.cart.values())

    def get_total(self):
        return sum(
            Decimal(v['price']) * int(v['qty'])
            for v in self.cart.values()
        )
