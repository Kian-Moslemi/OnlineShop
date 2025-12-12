from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=120)

    class Meta:
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=120)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='categories')
    price = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='products/%Y/%m/%d',blank=True)
    available = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def get_final_price(self):
        active_discount = self.discounts.filter(is_active=True).first()
        if active_discount:
            if active_discount.discount_type == 'percent':
                return self.price * (1 - active_discount.value / 100)
            else:
                return self.price - active_discount.value
        return self.price
    
    @property
    def active_discount(self):
        return self.discounts.filter(is_active=True).first()
    
    @property
    def has_discount(self):
        return self.discounts.filter(is_active=True).exists()
    

    @property
    def discount_fixed(self):
        return self.discounts.filter(discount_type='fixed').exists()    

    def __str__(self):
        return self.name
    

class Discount(models.Model):
    DISCOUNT_TYPE = (
        ('percent','درصدی'),
        ('fixed','مبلغ ثابت')
    )
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='discounts')
    discount_type = models.CharField(choices=DISCOUNT_TYPE,max_length=10)
    value = models.PositiveIntegerField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.product.name} - {self.value} - {self.discount_type}'


class Contact(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='contacts')
    full_name = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'message from {self.full_name}'
