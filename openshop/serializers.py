from rest_framework.fields import SerializerMethodField
from rest_framework.reverse import reverse
from rest_framework.serializers import HyperlinkedModelSerializer

from openshop.models import Product


class ProductSerializer(HyperlinkedModelSerializer):
    _links = SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'description', 'shop', 'location', 'price', 'discount', 'category', 'stock',
                  'is_available', 'picture', 'is_delete', '_links']

    def get__links(self, obj):
        request = self.context.get('request')
        return [
            {
                'rel': "self",
                'href': reverse('products-list', request=request),
                'action': 'POST',
                'types': 'application/json',
            },
            {
                'rel': "self",
                'href': reverse('products-detail', kwargs={'pk': obj.pk}, request=request),
                'action': 'GET',
                'types': 'application/json',
            },
            {
                'rel': 'self',
                'href': reverse('products-detail', kwargs={'pk': obj.pk}, request=request),
                'action': 'PUT',
                'types': 'application/json',
            },
            {
                'rel': "self",
                'href': reverse('products-detail', kwargs={'pk': obj.pk}, request=request),
                'action': 'DELETE',
                'types': 'application/json',
            }
        ]
