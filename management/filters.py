from django_filters import filterset
from .models import MenuItem
class MenuItemfilter(filterset.FilterSet):
    class Meta:
        model = MenuItem
        fields = {
            'price':['gte','lte'],
            'category_id':['exact']
        }