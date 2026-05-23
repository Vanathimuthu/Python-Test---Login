from django import forms 
from .models import *
class RegisterForm(forms.ModelForm):

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if email and Register.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('This email is already registered.')

        return email
    
    class Meta:
        model = Register
        fields = '__all__'
