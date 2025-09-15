from django.db import models
from restaurant.models import Table, Counter, Restaurant
from inventory.models import Item
from accounts.models import Customer
from django.utils.timezone import now

# Create your models here.

class TaxType(models.Model):
    name = models.CharField(max_length=100)
    
class Tax(models.Model):
    tax_type = models.ForeignKey(TaxType,on_delete=models.CASCADE)
    tax = models.DecimalField(max_digits=5,decimal_places=2)
    
class Order(models.Model):
    order_number = models.CharField(max_length=255,null=True,blank=True)
    restaurant = models.ForeignKey(Restaurant,on_delete=models.CASCADE)
    table = models.ForeignKey(Table,on_delete=models.CASCADE)
    tax =  models.ForeignKey(Tax,on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=7,decimal_places=2,null=True,blank=True)
    sub_total = models.DecimalField(max_digits=7,decimal_places=2,null=True,blank=True)
    counter = models.ForeignKey(Counter,on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self,*args,**kwargs):
        if not self.order_number:
            last_order = Order.objects.order_by('-id').first()
            if last_order and last_order.order_number:
                try:
                    last_number = int(last_order.order_number.split('-')[-1])
                except (ValueError, IndexError):
                    last_number = 0
                new_number = last_number + 1
            else:
                new_number = 1
            self.order_number = f"ORD-{new_number:06d}"  # ORD-000001 format

        super().save(*args, **kwargs)
        
        # total = sum(
        # item.item.price * item.quantity
        # for item in self.order_items.all()
        # )
        # print(total, "*-"*20)
        # if total != self.total_price:  # avoid infinite recursion
        #     self.total_price = total
        #     super().save(update_fields=["total_price"])
    
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order,related_name="order_items",on_delete=models.CASCADE)
    item = models.ForeignKey(Item,on_delete=models.CASCADE)
    quantity = models.IntegerField()

class BillFormat(models.Model):
    name = models.CharField(max_length=50)
    


class Billing(models.Model):
    bill_number = models.CharField(max_length=255, null=True, blank=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    billformat = models.ForeignKey(BillFormat, on_delete=models.CASCADE, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.bill_number:
            current_date = now()
            year = current_date.strftime("%Y")   # e.g. 2025
            month = current_date.strftime("%m")  # e.g. 09

            # Get last bill for the same year and month
            last_bill = Billing.objects.filter(
                bill_number__startswith=f"BILL-{year}-{month}"
            ).order_by('-id').first()

            if last_bill and last_bill.bill_number:
                try:
                    last_number = int(last_bill.bill_number.split('-')[-1])
                except (ValueError, IndexError):
                    last_number = 0
                new_number = last_number + 1
            else:
                new_number = 1

            # Format: BILL-YYYY-MM-XXX
            self.bill_number = f"BILL-{year}-{month}-{new_number:03d}"

        super().save(*args, **kwargs)


    
