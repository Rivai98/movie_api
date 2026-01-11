from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('movie_title', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'movie_title')
    search_fields = ('movie_title', 'content', 'user__username')
