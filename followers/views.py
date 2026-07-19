from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from .models import Follow


@login_required
def toggle_follow_view(request, user_id):
    """Toggle follow/unfollow a user. AJAX endpoint."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'POST required'}, status=405)

    target_user = get_object_or_404(User, id=user_id)

    # Cannot follow yourself
    if target_user == request.user:
        return JsonResponse({'success': False, 'error': 'Cannot follow yourself'}, status=400)

    follow = Follow.objects.filter(
        follower=request.user, following=target_user)

    if follow.exists():
        follow.delete()
        is_following = False
    else:
        Follow.objects.create(follower=request.user, following=target_user)
        is_following = True

    return JsonResponse({
        'success': True,
        'is_following': is_following,
        'followers_count': target_user.followers.count(),
    })
