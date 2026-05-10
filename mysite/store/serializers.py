from rest_framework import serializers
from .models import (
    UserProfile, SellerProfile, Follow,
    Collection, Category, Artwork,
    Bid, Like, Purchase, SendEmail
)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'phone_number', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class SellerProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = SellerProfile
        fields = ['id', 'is_verified', 'seller_price', 'seller_image']


class SellerProfileDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = SellerProfile
        fields = ['id', 'user', 'is_verified', 'seller_price',
                  'seller_image', 'seller_wallet', 'created_date']


class FollowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Follow
        fields = ['id', 'follower', 'following', 'created_date']
        read_only_fields = ['follower']


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class ArtworkListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = Artwork
        fields = ['id', 'title', 'image_art', 'price_art',
                  'category', 'is_on_sale', 'is_auction']


class BidSerializer(serializers.ModelSerializer):
    bid_user = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Bid
        fields = ['id', 'bid_user', 'amount', 'is_accepted', 'created_date']
        read_only_fields = ['bid_user']


class CollectionListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Collection
        fields = ['id', 'col_name', 'col_image']


class CollectionDetailSerializer(serializers.ModelSerializer):
    owner = UserProfileSimpleSerializer(read_only=True)
    artworks = serializers.SerializerMethodField()

    class Meta:
        model = Collection
        fields = ['id', 'owner', 'col_name', 'col_image', 'artworks', 'created_date']

    def get_artworks(self, obj):
        artworks = obj.artworks.all()
        return ArtworkListSerializer(artworks, many=True).data


class ArtworkDetailSerializer(serializers.ModelSerializer):
    creator  = UserProfileSimpleSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    bids     = serializers.SerializerMethodField()

    class Meta:
        model = Artwork
        fields = ['id', 'creator', 'collection', 'category', 'title',
                  'description', 'image_art', 'price_art',
                  'is_on_sale', 'is_auction', 'bids', 'created_date']

    def get_bids(self, obj):
        bids = obj.bids.all()
        return BidSerializer(bids, many=True).data


class LikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ['id', 'user', 'artwork', 'created_date']
        read_only_fields = ['user']


class PurchaseSerializer(serializers.ModelSerializer):
    buyer = UserProfileSimpleSerializer(read_only=True)

    class Meta:
        model = Purchase
        fields = ['id', 'artwork', 'buyer', 'price_purchase', 'created_date']
        read_only_fields = ['buyer', 'price_purchase']


class SendEmailSerializer(serializers.ModelSerializer):
    class Meta:
        model = SendEmail
        fields = ['id', 'email', 'created_date']