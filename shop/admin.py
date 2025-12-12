from django.contrib import admin
from .models import Category,Product,Discount,Contact

admin.site.register(Category)
admin.site.register(Contact)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {
            'fields': ('name','category',)}),
        ('info',{
            'fields': ('description','price','image')}),
        ('warehouse',{
            'fields': ('available','created','updated')}),
    )
    readonly_fields = ('created','updated')
    list_filter = ('price','available')
    search_fields = ['name','category__name']

@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {
            'fields': ('product',)}),
        ('Discount',{
            'fields': ('discount_type','value','is_active')}),
        ('Date',{
            'fields': ('start_date','end_date')}),
    )
    list_filter = ('discount_type','is_active')
