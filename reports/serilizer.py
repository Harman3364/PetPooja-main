from rest_framework import serializers
from orders.models import Order,OrderItem,Tax,TaxType
from restaurant.models import Restaurant,Table,Terminal,Counter
from accounts.models import Customer
from orders.serializer import OrderItemReadSerializer
from inventory.models import Item


class RestauranSerializerForOrder(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields =["name"]
        
        
class TableSerializerForOrder(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields =["table_number"]
        
class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = [ "name", "contact", "email"]

class TerminalSerializerForCounter(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields =["name"]

        
class CounterSerializer(serializers.ModelSerializer):
    terminal = TerminalSerializerForCounter()

    class Meta:
        model = Counter
        fields = ["terminal",]
        
class ItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ["name", "price"]
        
class OrderItemReadSerializer(serializers.ModelSerializer):
    item = ItemsSerializer()
    class Meta:
        model = OrderItem
        fields = ["item", "quantity"]
        

class TaxTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxType
        fields =["name"]
        
class TaxSerializer(serializers.ModelSerializer):
    tax_type = TaxTypeSerializer()

    class Meta:
        model = Tax
        fields = [ "tax", "tax_type"]

class OrderReportMonthWise(serializers.ModelSerializer):
    order_items = OrderItemReadSerializer(many=True, read_only=True)
    restaurant =RestauranSerializerForOrder()
    table = TableSerializerForOrder()
    customer = CustomerSerializer()
    counter = CounterSerializer()
    tax = TaxSerializer()
    class Meta :
        model = Order
        fields = [
            "id", "restaurant", "table", "tax",
            "counter", "customer", "order_items",
            "sub_total", "total_price", "order_number"
        ]