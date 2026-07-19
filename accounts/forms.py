from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    """User registration form with email field."""
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email',
            'class': 'form-input',
            'id': 'register-email',
        })
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Choose a username',
                'class': 'form-input',
                'id': 'register-username',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Create a password',
            'class': 'form-input',
            'id': 'register-password1',
        })
        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Confirm your password',
            'class': 'form-input',
            'id': 'register-password2',
        })

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                'A user with this email already exists.')
        return email


class LoginForm(AuthenticationForm):
    """User login form."""
    username = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Enter your username',
        'class': 'form-input',
        'id': 'login-username',
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Enter your password',
        'class': 'form-input',
        'id': 'login-password',
    }))


class ProfileEditForm(forms.ModelForm):
    """Form for editing user profile."""
    class Meta:
        model = Profile
        fields = ['bio', 'profile_image', 'banner_image']
        widgets = {
            'bio': forms.Textarea(attrs={
                'placeholder': 'Tell us about yourself...',
                'class': 'form-input form-textarea',
                'rows': 4,
                'id': 'edit-bio',
            }),
            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'form-input-file',
                'id': 'edit-profile-image',
                'accept': 'image/*',
            }),
            'banner_image': forms.ClearableFileInput(attrs={
                'class': 'form-input-file',
                'id': 'edit-banner-image',
                'accept': 'image/*',
            }),
        }


class UserSettingsForm(forms.ModelForm):
    """Form for updating user account settings."""
    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-input',
                'id': 'settings-username',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'id': 'settings-email',
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError(
                'A user with this email already exists.')
        return email

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('This username is already taken.')
        return username
