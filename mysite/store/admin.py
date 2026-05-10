from django.contrib import admin
from .models import (
    UserProfile, SellerProfile, Follow,
    Collection, Category, Artwork,
    Bid, Like, Purchase, SendEmail
)


class BidInline(admin.TabularInline):
    model = Bid
    extra = 1


class LikeInline(admin.TabularInline):
    model = Like
    extra = 1


class PurchaseInline(admin.TabularInline):
    model = Purchase
    extra = 1


class SellerProfileInline(admin.StackedInline):
    model = SellerProfile
    extra = 1


class ArtworkAdmin(admin.ModelAdmin):
    inlines = [BidInline, LikeInline, PurchaseInline]


class UserProfileAdmin(admin.ModelAdmin):
    inlines = [SellerProfileInline]


admin.site.register(UserProfile, UserProfileAdmin)
admin.site.register(SellerProfile)
admin.site.register(Follow)
admin.site.register(Collection)
admin.site.register(Category)
admin.site.register(Artwork, ArtworkAdmin)
admin.site.register(Bid)
admin.site.register(Like)
admin.site.register(Purchase)
admin.site.register(SendEmail)