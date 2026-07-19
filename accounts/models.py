from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    """
    Extended user profile linked to Django's built-in User model.
    Auto-created via post_save signal when a User is created.
    """
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(max_length=500, blank=True, default='')
    profile_image = models.ImageField(
        upload_to='profile_images/',
        default='defaults/default-avatar.png',
    )
    banner_image = models.ImageField(
        upload_to='banner_images/',
        default='defaults/default-banner.png',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username}'

    @property
    def followers_count(self):
        """Number of users following this user."""
        return self.user.followers.count()

    @property
    def following_count(self):
        """Number of users this user is following."""
        return self.user.following.count()

    @property
    def posts_count(self):
        """Number of posts by this user."""
        return self.user.posts.count()
