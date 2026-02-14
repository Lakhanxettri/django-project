from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Restaurant)
class ResturantAdmin(admin.ModelAdmin):
    list_display = ('name','address','phone','email','is_active')
    

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name','price','is_available')
    list_editable = ('is_available',)
    search_fields = ('name',)
    
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('table_number','capacity','is_available')
    list_editable = ('is_available',)
    search_fields = ('table_number',)
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('name',)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    #autocomplete_fields = ('order',)
    
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name','phone','email')
    search_fields = ('name','phone',)
    
    
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('STATUS_CHOICES','customer','created_by','status','created_at')
    inlines = [OrderItemInline]
    search_fields = ('customer__name',)
    
@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order','menu_item','quantity')
    search_fields = ('menu_item','quantity',)
    
@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('order','payment_method','amount','paid_at','is_successful')
    search_fields = ('order',)
    list_editable = ('is_successful','amount')