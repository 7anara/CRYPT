from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    ROLE_CHOICES = (
        ('seller', 'Seller'),
        ('buyer',  'Buyer'),
    )
    role = models.CharField(max_length=25, choices=ROLE_CHOICES, default='buyer')
    avatar = models.ImageField(upload_to='avatar/', null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} - {self.last_name}'


class SellerProfile(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE, related_name='seller_profile')
    is_verified = models.BooleanField(default=False)
    seller_price = models.DecimalField(max_digits=18, decimal_places=6, default=0)
    seller_image = models.ImageField(upload_to='seller_image/', null=True, blank=True)
    seller_wallet = models.CharField(max_length=100, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Seller: {self.user}'


class Follow(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE,related_name='following')
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE,related_name='followers')
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('follower', 'following')

    def __str__(self):
        return f'{self.follower} - {self.following}'


class Collection(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='collections')
    col_name = models.CharField(max_length=255)
    col_image = models.ImageField(upload_to='col_image/', null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.col_name


class Category(models.Model):
    category_name = models.CharField(max_length=100)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.category_name


class Artwork(models.Model):
    creator = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='artworks')
    collection = models.ForeignKey(Collection, on_delete=models.CASCADE, null=True, blank=True, related_name='artworks')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True, related_name='artworks')
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image_art = models.ImageField(upload_to='image_art/', null=True, blank=True)
    price_art = models.DecimalField(max_digits=18, decimal_places=6)
    is_on_sale = models.BooleanField(default=True)
    is_auction = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Bid(models.Model):
    artwork = models.ForeignKey(Artwork, on_delete=models.CASCADE, related_name='bids')
    bid_user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='bids')
    amount = models.DecimalField(max_digits=18, decimal_places=6)
    is_accepted  = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.bid_user} - {self.artwork} - {self.amount}'


class Like(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='likes')
    artwork = models.ForeignKey(Artwork, on_delete=models.CASCADE, related_name='likes')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} - {self.artwork}'


class Purchase(models.Model):
    artwork = models.ForeignKey(Artwork, on_delete=models.CASCADE, related_name='purchases')
    buyer = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='purchases')
    price_purchase = models.DecimalField(max_digits=18, decimal_places=6)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.buyer} - {self.artwork}'


class SendEmail(models.Model):
    email = models.EmailField(unique=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email