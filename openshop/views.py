from django.http import Http404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from openshop.models import Product
from openshop.serializers import ProductSerializer


# Create your views here.
class ProductList(APIView):
    def post(self, request):
        openshop = ProductSerializer(data=request.data, context={'request': request})
        if openshop.is_valid():
            openshop.save()
            return Response(openshop.data, status=status.HTTP_201_CREATED)

        return Response(openshop.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        products = Product.objects.all()
        name = request.query_params.get('name')
        if name:
            products = products.filter(name__icontains=name)
        location = request.query_params.get('location')
        if location:
            products = products.filter(location__icontains=location)
        serializers = ProductSerializer(products, many=True, context={'request': request})
        return Response({
            "products": serializers.data
        }, status=status.HTTP_200_OK)


class ProductDetail(APIView):
    def get_object(self, pk):
        try:
            return Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        product = self.get_object(pk)

        if product.is_delete:
            return Response(product, status=status.HTTP_404_NOT_FOUND)

        serializers = ProductSerializer(product, context={'request': request})
        return Response(serializers.data)

    def put(self, request, pk):
        product = self.get_object(pk=pk)
        serializers = ProductSerializer(product, data=request.data, context={'request': request})
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_200_OK)
        return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        product = self.get_object(pk=pk)

        # Hard delete: hapus permanen dari database
        # product.delete()

        # Soft delete: tandai sebagai terhapus tanpa menghapus
        product.is_delete = True
        product.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
