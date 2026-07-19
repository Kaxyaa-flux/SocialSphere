from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    """Form for creating and editing posts."""
    class Meta:
        model = Post
        fields = ['caption', 'image']
        widgets = {
            'caption': forms.Textarea(attrs={
                'placeholder': "What's on your mind?",
                'class': 'form-input form-textarea',
                'rows': 4,
                'id': 'post-caption',
                'maxlength': 2000,
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-input-file',
                'id': 'post-image',
                'accept': 'image/*',
            }),
        }
