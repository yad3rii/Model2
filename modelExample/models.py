import uuid
from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User
from django.db.models import Avg

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(null=False)
    
    price = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    imagePath = models.CharField(max_length=255, null=True)

    class Meta:
        db_table = 'dj_products'

    def __str__(self):
        return f"""
    '''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    ProductId: {self.id}
    Name: {self.name}
    Price: {self.price}
    Description: {self.description}
    '''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    """


class Project(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(null=False)
    members = models.ManyToManyField(User, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_progress(self):
       
        avg = self.tasks.aggregate(Avg('progress'))['progress__avg']
        return avg or 0

    class Meta:
        db_table = 'dj_projects'

    
class Task(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, related_name='tasks', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    description = models.TextField(null=False)
    progress = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'dj_tasks'

class WaterOrder(models.Model):
    DELIVERY_MONTHS_CHOICES = [
        ('1', 'Один місяць'),
        ('3', 'Три місяці'),
        ('6', 'Шість місяців'),
        ('12', 'Дванадцять місяців'),
    ]

    BOTTLE_VOLUME_CHOICES = [
        ('5', '5 літрів'),
        ('10', '10 літрів'),
        ('15', '15 літрів'),
    ]

    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")
    address = models.TextField(verbose_name="Адреса")
    delivery_months = models.CharField(
        max_length=2,
        choices=DELIVERY_MONTHS_CHOICES,
        verbose_name="Кількість місяців доставки"
    )
    bottle_volume = models.CharField(
        max_length=2,
        choices=BOTTLE_VOLUME_CHOICES,
        verbose_name="Об'єм балона води"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'water_orders'
        verbose_name = 'Замовлення води'
        verbose_name_plural = 'Замовлення води'

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.bottle_volume} л"