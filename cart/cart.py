from decimal import Decimal
from django.conf import settings
from catalog.models import Product


class Cart:
    def __init__(self, request):
        """
        Initialize the cart.
        Cart data is stored in Django sessions.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)

        if not cart:
            # create empty cart in session
            cart = self.session[settings.CART_SESSION_ID] = {}

        self.cart = cart

    def add(self, product, quantity=1, override=False):
        """
        Add product to cart or update its quantity.
        """
        product_id = str(product.id)

        if product_id not in self.cart:
            # Store price as string (JSON-safe!)
            self.cart[product_id] = {
                "quantity": 0,
                "price": str(product.price)
            }

        if override:
            self.cart[product_id]["quantity"] = quantity
        else:
            self.cart[product_id]["quantity"] += quantity

        self.save()

    def save(self):
        """Mark session as modified so it will be saved."""
        self.session[settings.CART_SESSION_ID] = self.cart
        self.session.modified = True

    def remove(self, product):
        """Remove product from cart."""
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """
        Iterate over items in cart and get products from DB.
        Convert price back to Decimal for calculations.
        """
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)

        cart = self.cart.copy()
        for product in products:
            cart_item = cart[str(product.id)]
            cart_item["product"] = product
            cart_item["price"] = Decimal(cart_item["price"])  # back to Decimal
            cart_item["subtotal"] = cart_item["price"] * cart_item["quantity"]
            yield cart_item

    def __len__(self):
        """Count all items in cart."""
        return sum(item["quantity"] for item in self.cart.values())

    def get_total_price(self):
        """Get total cost of cart."""
        return sum(
            Decimal(item["price"]) * item["quantity"]
            for item in self.cart.values()
        )

    def clear(self):
        """Remove cart from session."""
        self.session[settings.CART_SESSION_ID] = {}
        self.session.modified = True
