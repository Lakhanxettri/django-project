from rest_framework import serializers
from .models import *
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
#         #fields =['name']
#        # exclude = ['name']                   
    def save(self,**kwargs):
       validated_data = self.validated_data
       count =   Category.objects.filter(name = validated_data.get('name')).count()
       if count > 0:
           raise serializers.ValidationError({"detail":"The category already exits."})
       #category = Category.objects.create(name = validated_data.get('name'))
       category = self.Meta.model(**validated_data)                            #objects.create(name = validated_data('name'))
       category.save()
       return category
   
class MenuItemSerializer(serializers.ModelSerializer):
    restaurant_id = serializers.PrimaryKeyRelatedField(
        source='restaurant',
        queryset=Restaurant.objects.all(),
        write_only=True
    )
    category_id = serializers.PrimaryKeyRelatedField(
        source='category',
        queryset=Category.objects.all(),
        write_only=True
    )
    restaurant = serializers.StringRelatedField()
    category = serializers.StringRelatedField()
    class Meta:
        model = MenuItem
        fields =['restaurant_id','restaurant','category_id','category','name','price','is_available']
        

class OrderSerializer(serializers.ModelSerializer):
    restaurant_id = serializers.PrimaryKeyRelatedField(
        source='restaurant',
        queryset=Restaurant.objects.all(),
        write_only=True
    )
    customer_id = serializers.PrimaryKeyRelatedField(
        source='customer',
        queryset=Customer.objects.all(),
        write_only=True
    )
    created_by = serializers.StringRelatedField(read_only = True)
    restaurant = serializers.StringRelatedField(read_only = True)
    customer = serializers.StringRelatedField(read_only = True)
    class Meta:
        model = Order
        fields = ['id','customer_id','restaurant_id','restaurant', 'table', 'customer', 'created_by', 'status']

        
        
        
class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = '__all__'

class ResturantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'
    
class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'


    
#function based
# class CategorySerializer(serializers.Serializer):
#     name = serializers.CharField()
#     id = serializers.IntegerField(read_only = True)
    
#     def create(self, validated_data):
#         #return Category.objects.create(name = validated_data.get('name','id'))
#         return Category.objects.create(name = validated_data.get('name'))
       
    
#     def update(self, instance, validated_data):
#         instance.name = validated_data.get('name',instance.name)
#         instance.save()
#         return instance
        
