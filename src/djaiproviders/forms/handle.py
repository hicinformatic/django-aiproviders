from django import forms

from djaiproviders.models import Handle

class TestForm(forms.ModelForm):
    class Meta:
        model = Handle
        fields = ["provider", "model_name", "conversation", "context", "instruction"]
