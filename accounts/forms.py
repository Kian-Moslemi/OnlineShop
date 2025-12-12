from django.forms import forms
from django import forms
from .models import User
from django.core.exceptions import ValidationError

class SignUpForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['phone_number']
        widgets = {
            'phone_number':forms.TextInput(attrs={
                'class':'form-control',
            })
        }

        def save(self,commit=True):
            user = super().save(commit=False)
            user.set_unusable_password()
            if commit:
                user.save()
            return user
        
class LoginForm(forms.Form):
    phone_number = forms.CharField(max_length=20,
                                   widget=forms.TextInput(attrs={'class':'form-control'}))

    def clean(self):
        phone = self.cleaned_data.get('phone_number')
        try:
            self.user = User.objects.get(phone_number=phone)
        except User.DoesNotExist:
                raise ValidationError('کاربری با این شماره وجود ندارد')
        return self.cleaned_data
    
    
    def get_user(self):
        return self.user
    





        