from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Follow(models.Model):
    """
    Follow relationship between two users.
    Each user can only follow another user once. Cannot follow self.
    """
    follower = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='following',
    )
    following = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='followers',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.follower.username} follows {self.following.username}'

    def clean(self):
        if self.follower == self.following:
            raise ValidationError('A user cannot follow themselves.')

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
