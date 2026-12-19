
from django.contrib import admin
from django.urls import path, include

from helloworld.views import (
    BlogPostListCreateView,
    BlogPostDetailView
)


urlpatterns = [

    path('admin/', admin.site.urls),

    # Blog Post API
    path(
        'api/posts/',
        BlogPostListCreateView.as_view(),
        name='post-list-create'
    ),

    path(
        'api/posts/<int:pk>/',
        BlogPostDetailView.as_view(),
        name='post-detail'
    ),

    # Django login/logout for DRF
    path('api-auth/', include('rest_framework.urls')),

]
