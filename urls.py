from django.urls import path
from .views import *

urlpatterns = [
    path('posts/', PostListView.as_view()),
    path('posts/create/', PostCreateView.as_view()),
    path('posts/<int:pk>/', PostUpdateView.as_view()),
    path('posts/<int:pk>/delete/', PostDeleteView.as_view()),
    path('posts/<int:pk>/publish/', PostPublishView.as_view()),
]