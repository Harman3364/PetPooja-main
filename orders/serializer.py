from rest_framework import serializers
from inventory.serializer import ItemsSerializer,ItemCategorySerializerForItem
from inventory.models import Item
from accounts.models import Customer
from .models import( 
        TaxType,
        Tax,
        Order,
        # BillFormat,
        Billing,
        Order,
        OrderItem
)
from restaurant.models import(
    Restaurant,
    Table,
    Counter,
    Terminal 
)

# ---------------- TaxType Serializer ----------------

class TaxTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaxType
        fields = "__all__"

class TaxTypeSerializerForTax(serializers.ModelSerializer):
    class Meta:
        model = TaxType
        fields =["name"]

# ---------------- Tax Serializer ----------------

class TaxWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tax
        fields = ["id","tax","tax_type"]
        
class TaxReadSerializer(serializers.ModelSerializer):
    tax_type = TaxTypeSerializerForTax()

    class Meta:
        model = Tax
        fields = ["id", "tax", "tax_type"]

# ---------------- OrderItem Serializer ----------------

class OrderItemReadSerializer(serializers.ModelSerializer):
    item = ItemsSerializer()
    class Meta:
        model = OrderItem
        fields = [ "order", "item", "quantity"]
        
class OrderItemWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = ["id",  "item", "quantity"]

# ---------------- Customer Serializer ----------------

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = [ "name", "contact", "email"]

# ---------------- Order Serializer ----------------   
     
class RestauranSerializerForOrder(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields =["name"]
        
class TableSerializerForOrder(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields =["table_number"]
        
class TerminalSerializerForOrder(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields = ["name"]
        
class CounterSerializerForOrder(serializers.ModelSerializer):
    # restaurant = RestauranSerializerForOrder()
    terminal = TerminalSerializerForOrder()
    class Meta:
        model = Counter
        fields =["terminal"]

class OrderReadSerializer(serializers.ModelSerializer):
    order_items = OrderItemReadSerializer(many=True, read_only=True)
    restaurant =RestauranSerializerForOrder()
    table = TableSerializerForOrder()
    customer = CustomerSerializer()
    counter = CounterSerializerForOrder()
    class Meta:
        model = Order
        fields = [
            "id", "restaurant", "table",
            "counter", "customer","order_items",
            "created_at","updated_at","sub_total","total_price",
        ]
        
class OrderWriteSerializer(serializers.ModelSerializer):
    order_items = OrderItemWriteSerializer(many=True)

    class Meta:
        model = Order
        fields = [
            "id", "restaurant", "table", "tax",
            "counter", "customer", "order_items",
            "sub_total", "total_price", "order_number"
        ]
        read_only_fields = ["sub_total", "total_price", "order_number"]

    def create(self, validated_data):
        order_items_data = validated_data.pop("order_items", [])
        tax = validated_data.get("tax")  # Tax object will be here
        order = Order.objects.create(**validated_data)
        subtotal = 0
        for item_data in order_items_data:
            item = item_data["item"]
            qty = item_data["quantity"]
            line_total = item.price * qty
            subtotal += line_total
            OrderItem.objects.create(order=order, item=item, quantity=qty)
        order.sub_total = subtotal
        total = subtotal
        if tax:
            tax_rate = tax.tax / 100  # e.g., 18.00 -> 0.18
            total = subtotal + (subtotal * tax_rate)
        order.total_price = total
        order.save()

        return order

# ---------------- BillFormat Serializer ----------------

# class BillFormatSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = BillFormat
#         fields = "__all__"
        
# ---------------- Billing Serializer ----------------

class TableSerializerForBilling(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = ["table_number","capacity"]
        
class RestaurantSerializerForBilling(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ["name", "contact", "email", "GSTIN"]
    
class TaxTypeSerializerForBilling(serializers.ModelSerializer):
    class Meta :
        model = TaxType
        fields = ["name"]

class TaxSerializerForBilling(serializers.ModelSerializer):
    tax_type = TaxTypeSerializerForBilling()
    class Meta:
        model = Tax
        fields =["tax","tax_type"]
        
class TerminalSerializerForBilling(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields = ["name"]

class CounterSerializerForBilling(serializers.ModelSerializer):
    # restaurant = RestaurantSerializerForBilling()
    terminal = TerminalSerializerForBilling()
    class Meta:
        model = Counter
        fields =["terminal"]

class CustomerSerializerForBilling(serializers.ModelSerializer):
    class Meta :
        model = Customer
        fields =["name","email","contact"]
class ItemsSerializerForBIlling(serializers.ModelSerializer):
    # item_ingredients = ItemIngredientWriteSerializer(many=True, write_only=True)
    # item_ingredients_detail = ItemIngredientReadSerializer(source="itemingredient_set", many=True, read_only=True)
    item_category = ItemCategorySerializerForItem()
    class Meta:
        model = Item
        fields = [ "item_category", "name", "price",]
class OrderItemReadSerializerForBilling(serializers.ModelSerializer):
    item = ItemsSerializerForBIlling()
    class Meta:
        model = OrderItem
        fields = [ "order", "item", "quantity"]

class orderSerializerForBilling(serializers.ModelSerializer):
    order_items = OrderItemReadSerializerForBilling(many=True, read_only=True)
    # restaurant = RestaurantSerializerForBilling()
    table = TableSerializerForBilling()
    tax = TaxSerializerForBilling()
    counter = CounterSerializerForBilling()
    customer =CustomerSerializerForBilling()
    class Meta:
        model = Order
        fields = ["order_number","table","tax","total_price","sub_total","counter","customer","order_items"]
        
# class BillingFormatSerializerForBilling(serializers.ModelSerializer):
#     class Meta:
#         model = BillFormat
#         fields = ["name"]
class BillingWriteSerializer(serializers.ModelSerializer):
    order = serializers.PrimaryKeyRelatedField(queryset=Order.objects.all())
    # billformat = serializers.PrimaryKeyRelatedField(queryset=BillFormat.objects.all())

    class Meta:
        model = Billing
        fields = ["id", "order"]
        
class BillingReadSerializer(serializers.ModelSerializer):
    order = orderSerializerForBilling()
    restaurant = serializers.SerializerMethodField()
   
    class Meta:
        model = Billing
        fields = ["id","bill_number","restaurant","order","created_at","updated_at"]
        
    def get_restaurant(self, obj):
        # Access restaurant from order
        if obj.order and obj.order.restaurant:
            restaurant = obj.order.restaurant
            return {
                "name": restaurant.name,
                "contact": restaurant.contact,
                "email": restaurant.email,
                "GSTIN": restaurant.GSTIN,
            }
        return None
