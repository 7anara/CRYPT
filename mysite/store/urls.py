from django.urls import path, include
from rest_framework import routers
from .views import (
    RegisterView, LoginView, LogoutView,
    UserProfileViewSet, SellerListAPIView, SellerDetailAPIView,
    FollowViewSet, CategoryListAPIView,
    CollectionListAPIView, CollectionDetailAPIView,
    ArtworkListAPIView, ArtworkDetailAPIView, ArtworkViewSet,
    BidViewSet, LikeViewSet, PurchaseViewSet, SendEmailViewSet
)

router = routers.SimpleRouter()
router.register('users', UserProfileViewSet, basename='user')
router.register('artworks', ArtworkViewSet, basename='artwork-manage')
router.register('bids', BidViewSet, basename='bid')
router.register('likes', LikeViewSet, basename='like')
router.register('purchases', PurchaseViewSet, basename='purchase')
router.register('follows', FollowViewSet, basename='follow')
router.register('newsletter',SendEmailViewSet, basename='newsletter')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout', LogoutView.as_view(), name = 'logout'),
    path('sellers/', SellerListAPIView.as_view(), name='seller-list'),
    path('sellers/<int:pk>/', SellerDetailAPIView.as_view(), name='seller-detail'),
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('collections/', CollectionListAPIView.as_view(), name='collection-list'),
    path('collections/<int:pk>/', CollectionDetailAPIView.as_view(), name='collection-detail'),
    path('artworks/', ArtworkListAPIView.as_view(), name='artwork-list'),
    path('artworks/<int:pk>/', ArtworkDetailAPIView.as_view(), name='artwork-detail'),
    path('', include(router.urls)),
]