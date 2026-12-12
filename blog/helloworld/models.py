from django.db import models
from .models import User

# Create your models here.

class BlogPost(models.Model):
    users = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name = 'blog_posts'
    )
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    crated_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title