from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q, Count
from posts.models import Post


def landing_view(request):
    """Public landing page with hero, features, stats, and CTA."""
    if request.user.is_authenticated:
        return render(request, 'core/landing.html', {'is_authenticated': True})
    return render(request, 'core/landing.html')


@login_required
def search_view(request):
    """Search for users and posts."""
    query = request.GET.get('q', '').strip()
    users = []
    posts = []

    if query:
        # Search users by username
        users = User.objects.select_related('profile').filter(
            Q(username__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        ).exclude(id=request.user.id)[:20]

        # Search posts by caption
        posts = Post.objects.select_related('author__profile').prefetch_related(
            'likes', 'comments'
        ).filter(caption__icontains=query)[:20]

    # Get follow state for search results
    following_ids = set(
        request.user.following.values_list('following_id', flat=True)
    )

    liked_post_ids = set(
        request.user.liked_posts.values_list('post_id', flat=True)
    )

    context = {
        'query': query,
        'users': users,
        'posts': posts,
        'following_ids': following_ids,
        'liked_post_ids': liked_post_ids,
    }
    return render(request, 'core/search.html', context)


def custom_404(request, exception):
    """Custom 404 error page."""
    return render(request, 'core/404.html', status=404)


def custom_500(request):
    """Custom 500 error page."""
    return render(request, 'core/500.html', status=500)


def privacy_policy_view(request):
    """Privacy Policy page."""
    return render(request, 'core/privacy_policy.html')


def terms_of_service_view(request):
    """Terms of Service page."""
    return render(request, 'core/terms_of_service.html')


def cookie_policy_view(request):
    """Cookie Policy page."""
    return render(request, 'core/cookie_policy.html')
