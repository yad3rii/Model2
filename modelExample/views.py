from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.db.models import F
from django.http import HttpResponse, JsonResponse
from django.core.exceptions import ObjectDoesNotExist
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

import json

from .models import Product, Project, WaterOrder
from .forms import WaterOrderForm
def seed(request):
    Product.objects.create(
        name="Product 1", 
        description="Description for Product 1", 
        price=10.99).save()
    
    Product.objects.create(
        name="Product 2", 
        description="Description for Product 2", 
        price=20.99).save()
    
    Product.objects.create(
        name="Product 3", 
        description="Description for Product 3", 
        price=30.99).save()
    
    Product.objects.create(
        name="Product 4", 
        description="Description for Product 4", 
        price=40.99).save()
    return HttpResponse("Products seeded successfully.")  

def get_all_products(request):
    products = Product.objects.all().values('id', 'name', 'description', 'price')
    print_products(products)
    data = list(products)
    return JsonResponse(data, safe=False)

def print_products(products):
    if not products or len(products) <= 0:
        print("No products found.")
        return
    print(f"\n{'#'*20} Start Print:\n{'#'*20}")
    for product in products:
        print(product)
    print(f"\n{'#'*20} End Print:\n{'#'*20}")
   
def print_product(product):
    if not product:
        print("No product found.")
        return
    print(f"\n{'#'*20} Start Print:\n{'#'*20}")
    print(product)
    print(f"\n{'#'*20} End Print:\n{'#'*20}")

def print_products_view(request):
    seed(request)
    products = Product.objects.all()
    print_products(products)

#get all products
#products = Product.objects.all()
# -fieldName ASC, fieldName DESC
'''
products = Product.objects.all().order_by("name")
products = Product.objects.all().order_by("-price")

filter_products = Product.objects.filter(price=20.00)#all [roducts with price 20.00]
filter_products = Product.objects.filter(price__gt=20.00)#all products with price greater than 20.00
filter_products = Product.objects.filter(price__lte=20.00)#all products with price less than or equal to 20.00
filter_products = Product.objects.filter(price__in=[10, 300])#all products with price in the list [10, 300]
filter_products = Product.objects.filter(price__range=(10, 30))#all products with price in the range [10, 30]
filter_products = Product.objects.filter(name__exact="Product 1")#all products with name exactly "Product 1"\
filter_products = Product.objects.filter(name__contains="proDuct 1")#all products with name containing "product" (case-insensitive)
filter_products = Product.objects.filter(name__isstartswith="Pro")#all products with name starting with "Pro"
filter_products = Product.objects.filter(name__iendswith="ct 1")#all products with name ending with "ct 1"
filter_products = Product.objects.filter(name__isstartswith="Pro") & Product.objects.filter(price__gt=20.00)#all products with name starting with "Pro" and price greater than 20.00
filter_products = Product.objects.exclude(price=20.00)#all products != 20.00

try:
    product = Product.objects.get(id="24879a6752d24892958c94b36ee9faea")
    print_product(product)
except ObjectDoesNotExist:
    print("Product with id 24879a6752d24892958c94b36ee9faea does not exist.")

products = Product.objects.get_or_create(name="Product 5", description="Description for Product 5", price=50.99)

try:
    product = Product.objects.get(id="24879a6752d24892958c94b36ee9faea").delete()
except:
    pass


Product.objects.filter(id="24879a6752d24892958c94b36ee9faea").update(name = "Samsung", price=F("price") + 10)
'''


@method_decorator(csrf_exempt, name="dispatch")
class ProjectListView(View):
    def get(self, request):
        projects = Project.objects.all().values('id', 'name', 'description')
        data = list(projects)
        return JsonResponse(data, safe=False)
    def post(self, request):
        try:
            payload = json.loads(request.body)
            if not payload.get('name') or not payload.get('description'):
                return JsonResponse({'error': 'Name and description are required'}, status=400)
            project = Project.objects.create(
                name=payload.get('name'),
                description=payload.get('description')
            )
            return JsonResponse({'id': str(project.id), 'message': 'Project created successfully'}) 
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)



@method_decorator(csrf_exempt, name="dispatch")
class ProjectDetailView(View):
    def get(self, request, pk):
        try:
            project = Project.objects.prefetch_related('tasks').get(id=pk)
            data = {
                'id': str(project.id),
                'name': project.name,
                'description': project.description,
                'progress': project.get_progress(),
            }
            return JsonResponse(data)
        except ObjectDoesNotExist:
            return JsonResponse({'error': 'Project not found'}, status=404)
    
    def post(self, request, pk):
        try:
            project = Project.objects.prefetch_related('tasks').get(id=pk)
            payload = json.loads(request.body)
            project.tasks.create(
                name=payload.get('name'),
                description=payload.get('description'),
                progress=payload.get('progress')
            )
            return JsonResponse({'message': 'Task created successfully'})
        except ObjectDoesNotExist:
            return JsonResponse({'error': 'Project not found'}, status=404)
    

    from .forms import WaterOrderForm
from .models import WaterOrder


def water_order_create(request):
    if request.method == 'POST':
        form = WaterOrderForm(request.POST)

        if form.is_valid():
            form.save()
            return render(request, 'modelExample/water_order_success.html')
    else:
        form = WaterOrderForm()

    return render(request, 'modelExample/water_order.html', {'form': form})


def water_order_list(request):
    orders = WaterOrder.objects.all().order_by('-created_at')
    return render(request, 'modelExample/water_order_list.html', {'orders': orders})

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'modelExample/confirm_delete.html', {
        'object': product,
        'title': 'Видалення товару',
        'cancel_url': 'product_list'
    })


def water_order_delete(request, pk):
    order = get_object_or_404(WaterOrder, pk=pk)

    if request.method == 'POST':
        order.delete()
        return redirect('water_order_list')

    return render(request, 'modelExample/confirm_delete.html', {
        'object': order,
        'title': 'Видалення замовлення води',
        'cancel_url': 'water_order_list'
    })
def product_list(request):
    products = Product.objects.all()
    return render(request, 'modelExample/product_list.html', {'products': products})