from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import RegisterForm, LoginForm, ProfileEditForm, UserSettingsForm


def register_view(request):
    """Handle user registration."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request, f'Welcome to SocialSphere, {user.username}!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """Handle user login."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            # Redirect to 'next' if provided, otherwise home
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """Handle user logout."""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('landing')


@login_required
def profile_view(request, username):
    """Display user profile with their posts."""
    user = get_object_or_404(User, username=username)
    profile = user.profile
    posts = user.posts.select_related('author__profile').prefetch_related(
        'likes', 'comments'
    ).order_by('-created_at')

    # Check if current user is following this profile
    is_following = False
    if request.user.is_authenticated and request.user != user:
        is_following = request.user.following.filter(following=user).exists()

    context = {
        'profile_user': user,
        'profile': profile,
        'posts': posts,
        'is_following': is_following,
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def edit_profile_view(request):
    """Edit the logged-in user's profile."""
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=profile)

    return render(request, 'accounts/settings.html', {
        'profile_form': form,
        'user_form': UserSettingsForm(instance=request.user),
        'password_form': PasswordChangeForm(request.user),
        'active_tab': 'profile',
    })


@login_required
def settings_view(request):
    """Update user account settings (username, email, password, profile)."""
    profile = request.user.profile

    profile_form = ProfileEditForm(instance=profile)
    user_form = UserSettingsForm(instance=request.user)
    password_form = PasswordChangeForm(request.user)
    active_tab = 'account'

    if request.method == 'POST':
        action = request.POST.get('action', '')

        if action == 'update_account':
            user_form = UserSettingsForm(request.POST, instance=request.user)
            if user_form.is_valid():
                user_form.save()
                messages.success(request, 'Account settings updated!')
                return redirect('settings')
            active_tab = 'account'

        elif action == 'update_profile':
            profile_form = ProfileEditForm(
                request.POST, request.FILES, instance=profile)
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, 'Profile updated successfully!')
                return redirect('settings')
            active_tab = 'profile'

        elif action == 'update_password':
            password_form = PasswordChangeForm(request.user, request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, 'Password changed successfully!')
                return redirect('settings')
            active_tab = 'password'

    context = {
        'profile_form': profile_form,
        'user_form': user_form,
        'password_form': password_form,
        'active_tab': active_tab,
    }
    return render(request, 'accounts/settings.html', context)
