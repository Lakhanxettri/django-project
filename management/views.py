from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework import mixins
from rest_framework.generics import GenericAPIView
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import viewsets
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import PageNumberPagination
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from .filters import MenuItemfilter
from rest_framework.permissions import IsAuthenticated,IsAuthenticatedOrReadOnly

# Create your views here.

#CLASS BASED

# class Category_list(APIView):
#     def get(self,request):
#         category = Category.objects.all()
#         serializer = CategorySerializer(category,many = True)
#         return Response(serializer.data)
        
#     def post(self,request):
#         serializer = CategorySerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response({"data":"New data added."},status = status.HTTP_201_CREATED)
    
# class Category_details(APIView):
#     def get(self,request,id):
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category)
#         return Response(serializer.data)
    
#     def put(self,request,id):
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category,data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response({"data":"New data updated."},status = status.HTTP_201_CREATED)
        
#     def delete(self,request,id):
#           category = Category.objects.get(id = id)
#           category.delete()
#           return Response({"data":"The data have been deleted."},status = status.HTTP_204_NO_CONTENT)
class CategoryViewset(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    pagination_class = PageNumberPagination
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    
class OrderViewset(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
class MenuItemViewset(ModelViewSet):
    queryset = MenuItem.objects.all().select_related('category')
    serializer_class = MenuItemSerializer
    pagination_class = PageNumberPagination
    filter_backends = [filters.SearchFilter,DjangoFilterBackend]
    #search_fields = ['name', 'price']
    #filterset_fields = ['category__name', 'price']
    filterset_class = MenuItemfilter
   
    


        
        
class Table_list(APIView):
    def get(self,request):
        tables = Table.objects.all()
        serializer = TableSerializer(tables,many = True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = TableSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"data":"New data added."},status = status.HTTP_201_CREATED)
        
class Table_details(APIView):
    def get(self,request,id):
         table = Table.objects.get(id = id)
         serializer = TableSerializer(table)
         return Response(serializer.data)
    
    def put(self,request,id):
        table = Table.objects.get(id = id)
        serializer = TableSerializer(table,data = request.data)
        serializer.is_valid(raise_exception = True)
        serializer.save()
        return Response({"data":"New data updated."},status = status.HTTP_201_CREATED)
    
         
    def delete(self,request,id):
          table = Table.objects.get(id = id)
          table.delete()
          return Response({"data":"The data have been deleted."},status = status.HTTP_204_NO_CONTENT)
        
        
class ResturantList(
    mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView
):
    queryset = Restaurant.objects.all()
    serializer_class = ResturantSerializer
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
class ResturantDetail(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView,
):
    queryset = Restaurant.objects.all()
    serializer_class = ResturantSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)

class Customerlist(ListCreateAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class Customerdetails(RetrieveUpdateDestroyAPIView):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    

#FUNCTION BASED

# @api_view(['GET','POST',])
# def Category_list(request):
#     if request.method == "GET":
#       category = Category.objects.all()
#       serializer = CategorySerializer(category,many = True)
#       return Response(serializer.data)
#     elif request.method == "POST":
#         serializer = CategorySerializer(data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response({"data":"New data added."},status = status.HTTP_201_CREATED)

# @api_view(['GET','DELETE','PUT'])
# def Category_details(request,id):
#     if request.method == "GET":
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category)
#         return Response(serializer.data)
#     elif request.method == "DELETE":
#          category = Category.objects.get(id = id)
#          category.delete()
#          return Response({"data":"The data have been deleted."},status = status.HTTP_204_NO_CONTENT)
#     elif request.method == 'PUT':
#         category = Category.objects.get(id = id)
#         serializer = CategorySerializer(category,data = request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response({"data":"New data updated."},status = status.HTTP_201_CREATED)
        
