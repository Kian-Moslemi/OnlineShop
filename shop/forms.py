from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['full_name','text']
        widgets = {
            'full_name':forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'نام‌ونام‌خانوادگی '
            }),
            'text':forms.Textarea(attrs={
                'class':'form-control',
                'placeholder':'پیام خود را بنویسید'
            }),
        }
