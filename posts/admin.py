from django.contrib import admin
from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['author', 'caption', 'created_at']
    search_fields = ['caption', 'author__username']
    list_filter = ['created_at']
    readonly_fields = ['created_at', 'updated_at']
