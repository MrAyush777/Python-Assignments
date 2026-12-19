from django.contrib import admin
from .models import BlogPost


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'title',
        'created_at'
    )

    search_fields = ('title', 'content')

    list_filter = ('created_at',)