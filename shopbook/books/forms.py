from django import forms

class OrderForm(forms.Form):
    full_name = forms.CharField(label="ПІБ", max_length=100, widget=forms.TextInput(attrs={"class": "form-control"}))
    phone = forms.CharField(label="Телефон", max_length=30, widget=forms.TextInput(attrs={"class": "form-control"}))
    email = forms.EmailField(label="Email", required=False, widget=forms.EmailInput(attrs={"class": "form-control"}))
    address = forms.CharField(label="Адреса доставки", widget=forms.Textarea(attrs={"rows": 3, "class": "form-control"}))