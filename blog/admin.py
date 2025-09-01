from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Post, Comment

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at", "slug")
    prepopulated_fields = {"slug": ("title",)}   # auto-generate slug from title
    search_fields = ("title", "content", "author__username")
    list_filter = ("created_at", "author")
    ordering = ("-created_at",)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("post", "user", "text", "created_at")
    search_fields = ("text", "user__username", "post__title")
    list_filter = ("created_at", "user")
    ordering = ("-created_at",)
