from django import forms
from .models import AgentApplication


class AgentApplicationForm(forms.ModelForm):
    class Meta:
        model = AgentApplication
        fields = ["full_name", "phone", "message"]
        widgets = {
            "full_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Your full name",
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Your phone number",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Tell us why you want to become an agent",
                }
            ),
        }