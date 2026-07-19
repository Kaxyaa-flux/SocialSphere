from django import forms
from .models import Comment


class CommentForm(forms.ModelForm):
    """Form for adding a comment to a post."""
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.TextInput(attrs={
                'placeholder': 'Write a comment...',
                'class': 'form-input comment-input',
                'id': 'comment-content',
                'maxlength': 1000,
                'autocomplete': 'off',
            }),
        }
