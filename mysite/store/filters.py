import django_filters
from .models import Artwork, Bid


class ArtworkFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price_art', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price_art', lookup_expr='lte')

    class Meta:
        model = Artwork
        fields = ['category', 'is_on_sale', 'is_auction', 'min_price', 'max_price']


class BidFilter(django_filters.FilterSet):
    min_amount = django_filters.NumberFilter(field_name='amount', lookup_expr='gte')
    max_amount = django_filters.NumberFilter(field_name='amount', lookup_expr='lte')

    class Meta:
        model = Bid
        fields = ['artwork', 'is_accepted', 'min_amount', 'max_amount']