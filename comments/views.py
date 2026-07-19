from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from posts.models import Post
from .models import Comment
from .forms import CommentForm


@login_required
def add_comment_view(request, post_id):
    """Add a comment to a post. Supports both AJAX and standard form submission."""
    post = get_object_or_404(Post, id=post_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()

            # Return JSON for AJAX requests
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'comment': {
                        'id': comment.id,
                        'content': comment.content,
                        'author': comment.author.username,
                        'profile_image': comment.author.profile.profile_image.url,
                        'created_at': comment.created_at.strftime('%b %d, %Y'),
                        'is_owner': True,
                    },
                    'comments_count': post.comments_count,
                })

            messages.success(request, 'Comment added!')
            return redirect('post_detail', post_id=post.id)

    return redirect('post_detail', post_id=post.id)


@login_required
def delete_comment_view(request, comment_id):
    """Delete a comment. Only the comment author can delete."""
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.author != request.user:
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=403)
        messages.error(request, 'You cannot delete this comment.')
        return redirect('post_detail', post_id=comment.post.id)

    post_id = comment.post.id
    post = comment.post
    comment.delete()

    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'comments_count': post.comments_count,
        })

    messages.success(request, 'Comment deleted.')
    return redirect('post_detail', post_id=post_id)
