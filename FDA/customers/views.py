from django.shortcuts import render
from django.views import View
from .models import *
# Create your views here.
class About(View):
    def get(self, request, *args, **kwargs):  
        # this runs when someone VISITS the page
        return render(request, 'customers/about.html')
class Index(View): 
    def get(self, request, *args, **kwargs):
        return render(request=request, template_name='customers/index.html')
class Order(View): 
    def get(self, request, *args, **kwargs):
       
        appetizers = MenuItem.objects.filter(category__name__contains='Appetizer')
        entres = MenuItem.objects.filter(category__name__contains='Entre')
        desserts = MenuItem.objects.filter(category__name__contains='Dessert')
        drinks = MenuItem.objects.filter(category__name__contains='Drink')

        context= {
            'appetizers': appetizers,
            'entres': entres,
            'desserts': desserts,
            'drinks': drinks
        }
        return render(request=request, template_name='customers/order.html', context=context)
    def post(self, request, *args, **kwargs): 
        order_items = {
            'items': []
        }
        items = request.POST.getlist('items[]')
        for item in items: 
            menu_item = MenuItem.objects.get(pk=int(item))    
            item_data = {
                'id': menu_item.pk, 
                'name': menu_item.name,
                'price': menu_item.price 
            }
            order_items['items'].append(item_data)
        price = 0
        item_ids = []
        for item in order_items['items']: 
            price += item['price']
            item_ids.append(item['id'])
        order = OrderModel.objects.create(price = price)
        order.items.add(*item_ids)
        context = {
            'items': order_items ['items'], 
            'price': price 
            
        }
        return render(request=request, template_name='customers/order_confirmation.html', context=context)