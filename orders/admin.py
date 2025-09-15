from django.contrib import admin
from .models import (
    BillFormat,
    Billing,
    TaxType,
    Tax,
    Order,
    OrderItem
)

# Register your models here.
class BillFormatAdmin(admin.ModelAdmin):    
    list_display = ('id','name')
admin.site.register(BillFormat,BillFormatAdmin)

class BillingAdmin(admin.ModelAdmin):    
    list_display = ('id','billformat',"order",)
admin.site.register(Billing,BillingAdmin)

class TaxTypeAdmin(admin.ModelAdmin):    
    list_display = ('id','name',)
admin.site.register(TaxType,TaxTypeAdmin)

class TaxAdmin(admin.ModelAdmin):    
    list_display = ('id','tax',)
admin.site.register(Tax,TaxAdmin)

class OrderAdmin(admin.ModelAdmin):    
    list_display = ('id','customer',"order_number","sub_total","total_price",)
admin.site.register(Order,OrderAdmin)

class OrderItemAdmin(admin.ModelAdmin):    
    list_display = ('id','item','quantity',"order",)
admin.site.register(OrderItem,OrderItemAdmin)
