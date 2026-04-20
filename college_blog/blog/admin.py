from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = ['title', 'author', 'publish', 'status']   # ⭐ NEW

    list_filter = ['status', 'created', 'publish', 'author']  # ⭐ NEW

    search_fields = ['title', 'body']   # ⭐ NEW

    prepopulated_fields = {'slug': ('title',)}   # ⭐ NEW

    raw_id_fields = ['author']   # ⭐ NEW

    date_hierarchy = 'publish'   # ⭐ NEW

    ordering = ['status', 'publish']   # ⭐ NEW