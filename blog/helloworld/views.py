from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import BlogPost
from .serializers import BlogPostSerializer
from .permissions import IsOwner
from .filters import BlogPostFilter


# List all blog posts and create a new post
class BlogPostListCreateView(generics.ListCreateAPIView):

    serializer_class = BlogPostSerializer

    permission_classes = [IsAuthenticated]

    filterset_class = BlogPostFilter

    search_fields = ['title', 'content']

    ordering_fields = ['id']

    ordering = ['id']

    def get_queryset(self):
        return BlogPost.objects.filter(
            user=self.request.user
        ).order_by('id')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# Retrieve, update and delete a particular blog post
class BlogPostDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = BlogPostSerializer

    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        return BlogPost.objects.filter(
            user=self.request.user
        )
