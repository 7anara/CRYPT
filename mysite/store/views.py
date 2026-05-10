from rest_framework import viewsets, generics, status
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import (
    UserProfile, SellerProfile, Follow,
    Collection, Category, Artwork,
    Bid, Like, Purchase, SendEmail
)
from .serializers import (
    UserProfileSerializer,
    SellerProfileListSerializer, SellerProfileDetailSerializer,
    FollowSerializer, CategorySerializer,
    CollectionListSerializer, CollectionDetailSerializer,
    ArtworkListSerializer, ArtworkDetailSerializer,
    BidSerializer, LikeSerializer,
    PurchaseSerializer, SendEmailSerializer, UserRegisterSerializer, LoginSerializer
)
from .permissions import IsBuyer, IsSeller
from .pagination import ArtworkPagination, SellerPagination
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import ArtworkFilter, BidFilter


class RegisterView(generics.CreateAPIView):
    serializer_class = UserRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(APIView):
    def post(self, request):
        try:
            refresh_token = request.data.get('refresh')
            if not refresh_token:
                return Response({'detail': 'Refresh токен не предоставлен.'}, status=status.HTTP_400_BAD_REQUEST)
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'detail': 'Вы успешно вышли.'}, status=status.HTTP_200_OK)
        except TokenError as e:
            return Response({'detail': 'Недействительный токен.'}, status=status.HTTP_400_BAD_REQUEST)



class UserProfileViewSet(viewsets.ModelViewSet):
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class SellerListAPIView(generics.ListAPIView):
    queryset = SellerProfile.objects.all().order_by('-seller_price')
    serializer_class = SellerProfileListSerializer
    permission_classes = [AllowAny]
    pagination_class = SellerPagination
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['user__first_name', 'user__last_name', 'seller_wallet']
    ordering_fields = ['seller_price', 'created_date']


class SellerDetailAPIView(generics.RetrieveAPIView):
    queryset = SellerProfile.objects.all()
    serializer_class = SellerProfileDetailSerializer
    permission_classes = [AllowAny]


class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all()
    serializer_class = FollowSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(follower=self.request.user)


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    filter_backends = [SearchFilter]
    search_fields = ['category_name']


class CollectionListAPIView(generics.ListAPIView):
    queryset = Collection.objects.all()
    serializer_class = CollectionListSerializer
    permission_classes = [AllowAny]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['col_name', 'owner__first_name', 'owner__last_name']
    ordering_fields = ['created_date']


class CollectionDetailAPIView(generics.RetrieveAPIView):
    queryset = Collection.objects.all()
    serializer_class = CollectionDetailSerializer
    permission_classes = [AllowAny]


class ArtworkListAPIView(generics.ListAPIView):
    queryset = Artwork.objects.all()
    serializer_class = ArtworkListSerializer
    permission_classes = [AllowAny]
    pagination_class = ArtworkPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ArtworkFilter
    search_fields = ['title', 'description', 'creator__first_name', 'creator__last_name']
    ordering_fields = ['price_art', 'created_date']


class ArtworkDetailAPIView(generics.RetrieveAPIView):
    queryset = Artwork.objects.all()
    serializer_class = ArtworkDetailSerializer
    permission_classes = [AllowAny]


class ArtworkViewSet(viewsets.ModelViewSet):
    queryset = Artwork.objects.all()
    serializer_class = ArtworkListSerializer
    permission_classes = [IsAuthenticated, IsSeller]

    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)


class BidViewSet(viewsets.ModelViewSet):
    queryset = Bid.objects.all()
    serializer_class = BidSerializer
    permission_classes = [IsAuthenticated, IsBuyer]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = BidFilter
    ordering_fields = ['amount', 'created_date']

    def perform_create(self, serializer):
        serializer.save(bid_user=self.request.user)


class LikeViewSet(viewsets.ModelViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PurchaseViewSet(viewsets.ModelViewSet):
    queryset = Purchase.objects.all()
    serializer_class = PurchaseSerializer
    permission_classes = [IsAuthenticated, IsBuyer]

    def perform_create(self, serializer):
        artwork = serializer.validated_data['artwork']
        serializer.save(
            buyer=self.request.user,
            price_purchase=artwork.price_art
        )
        seller_profile = artwork.creator.seller_profile
        seller_profile.seller_price += artwork.price_art
        seller_profile.save()


class SendEmailViewSet(viewsets.ModelViewSet):
    queryset = SendEmail.objects.all()
    serializer_class = SendEmailSerializer
    permission_classes = [AllowAny]