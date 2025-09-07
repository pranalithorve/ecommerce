from django import forms
from .models import Orders

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['first_name', 'last_name', 'email', 'address', 'city', 'postal_code']

from django import forms

class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=100, label="Full Name")
    email = forms.EmailField(label="Email")
    address = forms.CharField(widget=forms.Textarea, label="Address")
    payment_method = forms.ChoiceField(
        choices=[('cod', 'Cash on Delivery'), ('card', 'Credit/Debit Card')],
        widget=forms.RadioSelect
    )
