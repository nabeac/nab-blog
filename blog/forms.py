
from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "phone", "email", "message"]

        widgets = {
            "name": forms.TextInput(attrs={"id": "contact-name"}),
            "phone": forms.TextInput(attrs={"id": "contact-phone"}),
            "email": forms.EmailInput(attrs={"id": "contact-email"}),
            "message": forms.Textarea(attrs={"id": "contact-message"}),
        }
