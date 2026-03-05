from django import forms
from .models import Message

class ComposeForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['recipient', 'text']
        widgets = {
            'text': forms.Textarea(attrs={'rows':4, 'placeholder':'Напиши сообщение...'}),
        }
