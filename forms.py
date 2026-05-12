from django import forms
from app01.models import ContactUs

class ContactUsForm(forms.ModelForm):
    
    class Meta:
        model = ContactUs
        fields = ('name', 'email', 'subject', 'message', )