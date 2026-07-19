from django.db import models
from django.contrib.auth.models import User


class Post(models.Model):
    """
    User-created post with optional image attachment.
    """
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
    )
    caption = models.TextField(max_length=2000)
    image = models.ImageField(
        upload_to='post_images/',
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author.username}: {self.caption[:50]}'

    @property
    def likes_count(self):
        """Number of likes on this post."""
        return self.likes.count()

    @property
    def comments_count(self):
        """Number of comments on this post."""
        return self.comments.count()
