from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from .views import PostViewSet, CommentViewSet, LikeViewSet, register, logout, current_user

router = DefaultRouter()
router.register('posts', PostViewSet, basename='posts')
router.register('comments', CommentViewSet, basename='comments')
router.register('likes', LikeViewSet, basename='likes')

urlpatterns = [
    path('register/', register),
    path('login/', obtain_auth_token, name='api_token_auth'), 
    path('logout/', logout),
    path('user/', current_user),
    path('', include(router.urls)),
]
