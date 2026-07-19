from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Post
from .forms import PostForm
from comments.forms import CommentForm


@login_required
def home_view(request):
    """Home feed showing latest posts from all users."""
    posts = Post.objects.select_related('author__profile').prefetch_related(
        'likes', 'comments__author__profile'
    ).all()

    # Suggested users: users the current user is not following (exclude self)
    following_ids = request.user.following.values_list(
        'following_id', flat=True)
    suggested_users = User.objects.select_related('profile').exclude(
        id__in=following_ids
    ).exclude(id=request.user.id)[:5]

    # Trending posts: posts with most likes
    trending_posts = Post.objects.select_related('author__profile').prefetch_related(
        'likes'
    ).all()[:5]

    # Get IDs of posts liked by current user for UI state
    liked_post_ids = set(
        request.user.liked_posts.values_list('post_id', flat=True)
    )

    context = {
        'posts': posts,
        'suggested_users': suggested_users,
        'trending_posts': trending_posts,
        'liked_post_ids': liked_post_ids,
        'post_form': PostForm(),
        'comment_form': CommentForm(),
    }
    return render(request, 'posts/home.html', context)


@login_required
def create_post_view(request):
    """Create a new post."""
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Post published!')
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'posts/create.html', {'form': form})


@login_required
def post_detail_view(request, post_id):
    """View a single post with all comments."""
    post = get_object_or_404(
        Post.objects.select_related('author__profile').prefetch_related(
            'likes', 'comments__author__profile'
        ),
        id=post_id,
    )

    liked_post_ids = set(
        request.user.liked_posts.values_list('post_id', flat=True)
    )

    context = {
        'post': post,
        'comment_form': CommentForm(),
        'liked_post_ids': liked_post_ids,
    }
    return render(request, 'posts/detail.html', context)


@login_required
def edit_post_view(request, post_id):
    """Edit an existing post. Only the author can edit."""
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return HttpResponseForbidden('You cannot edit this post.')

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated!')
            return redirect('post_detail', post_id=post.id)
    else:
        form = PostForm(instance=post)

    return render(request, 'posts/edit.html', {'form': form, 'post': post})


@login_required
def delete_post_view(request, post_id):
    """Delete a post. Only the author can delete."""
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return HttpResponseForbidden('You cannot delete this post.')

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted.')
        return redirect('home')

    return render(request, 'posts/detail.html', {'post': post})
