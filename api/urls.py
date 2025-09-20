from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, CommentViewSet, LikeViewSet, register, logout
from rest_framework import routers
from api.views import PostViewSet

router = DefaultRouter()
router.register('posts', PostViewSet)
router.register('comments', CommentViewSet)
router.register('likes', LikeViewSet)



router = routers.DefaultRouter()
router.register('posts', PostViewSet, basename='post') 

urlpatterns = [
    path('register/', register),
    path('logout/', logout),
    path('', include(router.urls)),
]
