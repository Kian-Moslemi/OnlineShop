from django.contrib import admin
from .models import Orders,OrderItem
import csv
from django.http import HttpResponse


def orders_csv(modeladmin,request,queryset):
    response = HttpResponse(content_type = 'text/csv')
    response['Content-Disposition'] = 'attachment; filename="orders.csv"'
    writer = csv.writer(response)
    writer.writerow(['id','name','last_name','user','email','address','postal_code','craeted','paid'])
    for record in queryset:
        orders_list = []
        orders_list.append(record.id)
        orders_list.append(record.name)
        orders_list.append(record.last_name)
        orders_list.append(record.user)
        orders_list.append(record.email)
        orders_list.append(record.address)
        orders_list.append(record.postal_code)
        orders_list.append(record.created)
        orders_list.append(record.paid)
        writer.writerow(orders_list)
    return response
orders_csv.short_description = "orders csv"





class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']


@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    fieldsets = (
        (None,{
        'fields': ('user',)}),
        ('Full name',{
        'fields': ('name','last_name')}),
        ('Personal info',{
        'fields': ('email','address','postal_code')}),
        ('Other',{
        'fields': ('paid','created')}),
    )
    
    list_display = ['id','name','last_name','user','created','paid']
    list_filter = ('paid','created')
    inlines = [OrderItemInline]
    readonly_fields = ('created',)
    search_fields = ['name','user__phone_number']
    actions = [orders_csv]
    ordering = ['-id']




