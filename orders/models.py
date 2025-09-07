from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User


class Orders(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, blank=True)
    email = models.EmailField()
    address = models.CharField(max_length=50)
    city = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    created = models.DateTimeField(auto_now_add=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Order {self.id}"

    @property
    def fullname(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())

    

class OrderItem(models.Model):
    order = models.ForeignKey(
        Orders, related_name="items", on_delete=models.CASCADE
    )
    product = models.ForeignKey(
        "catalog.Product", related_name="order_items", on_delete=models.CASCADE
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"Item {self.id} - {self.product.name}"

    def get_cost(self):
        return self.price * self.quantity


class Payment(models.Model):
    PAYMENT_METHODS = (
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI'),
        ('CARD', 'Card'),
        ('NETBANKING', 'Net Banking'),
        ('WALLET', 'Wallet'),
    )

    order = models.ForeignKey(Orders, on_delete=models.CASCADE, related_name="payments")
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="Pending")  # Pending, Success, Failed
    created = models.DateTimeField(auto_now_add=True)

    # 🔥 New field for reference details
    details = models.CharField(max_length=255, blank=True, null=True, help_text="UPI Ref ID / Card No / Transaction ID")


    def __str__(self):
        return f"Payment for Order {self.order.id} via {self.method}"

    def clean(self):
        """Validation: amount must equal order total"""
        if self.amount != self.order.get_total_cost():
            raise ValidationError(
                f"Payment amount ({self.amount}) must match order total ({self.order.get_total_cost()})."
            )

    def save(self, *args, **kwargs):
        self.full_clean()  # runs validation before saving
        super().save(*args, **kwargs)
