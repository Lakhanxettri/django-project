from django.urls import path
from .views import *
from rest_framework import routers
routers = routers.DefaultRouter()
routers.register('category',CategoryViewset,basename='category')
routers.register('order',OrderViewset,basename='order')
routers.register('menuitem',MenuItemViewset,basename='menuitem')
urlpatterns = [
    # path('category/',Category_list.as_view()),
    # path('category/<id>/',Category_details.as_view()),
    path('table/<id>/',Table_details.as_view()),
    path('table/',Table_list.as_view()),
    path('resturant/',ResturantList.as_view()),
    path('resturant/<int:pk>/',ResturantDetail.as_view()),
    path('customer/',Customerlist.as_view()),
    path('customer/<int:pk>/',Customerdetails.as_view()),
    
    
   
]+routers.urls