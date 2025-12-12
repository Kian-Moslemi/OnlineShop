from django import forms
from .models import Orders

class OrderForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ['name','last_name','email','postal_code','address']
        widgets = {
            'name':forms.TextInput(attrs={
                'class':'form-control form-group',
                'placeholder':'نام'
            }),
            'last_name':forms.TextInput(attrs={
                'class':'form-control form-group',
                'placeholder':'نام‌خانوادگی'
            }),
            'email':forms.EmailInput(attrs={
                'class':'form-control form-group',
                'placeholder':'example@email.com'
            }),
            'postal_code':forms.TextInput(attrs={
                'class':'form-control form-group',
                'placeholder':'کدپستی'
            }),
            'address':forms.Textarea(attrs={
                'class':'form-control form-group',
                'placeholder':'ادرس'
            }),
        }
        labels = {
            'name':'نام',
            'last_name':'نام‌خانوادگی',
            'email':'ایمیل',
            'postal_code':'کد‌پستی',
            'address':'ادرس'
        }
