from django.contrib.auth import authenticate
from django.core.mail import send_mail
from rest_framework import serializers
from .models import User,Role,Customer
from orders.serializer import OrderItemReadSerializer
from orders.models import Order,OrderItem
from inventory.models import Item
from restaurant.models import Counter,Terminal
# from restaurant.serializer import CounterSerializerWrite
from rest_framework_simplejwt.tokens import RefreshToken
import random


class CustomerSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=False, allow_blank=True)
    class Meta:
        model = Customer
        fields = ["id","name","contact","email"]

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(max_length = 100)
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = User.objects.get(username=data['username'])
        user = authenticate(email=user.email, password=data['password'])
        print(user)
        if not user:
            raise serializers.ValidationError("Invalid credentials.")
        # if not user.is_verified:
        #     raise serializers.ValidationError("Please verify your email using OTP.")
        return user
    
    
class RegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['name','email','contact','username']

    def create(self, validated_data):
        validated_data['password'] = str(random.randint(19429838,98129838192))
        user = User.objects.create_user(**validated_data)
        user.generate_otp()
        print('xxxx otp xxxxxx')
        print(user.otp)
        send_mail(
            subject="Your OTP for Petpooja",
            message=f"Hello {user.name},\n\nYour OTP is: {user.otp}",
            from_email='petpooja40@gmail.com',
            recipient_list=[user.email],
            fail_silently=False,
        )
        # print(user)
        # self.generated_password = validated_data['password']
        return user
    
    # def to_representation(self, instance):
    #     data = super().to_representation(instance)

    #     # Add custom response data
    #     # data['password'] = getattr(self, 'generated_password', None)

    #     return data
    
    
# class VerifyOTPSerializer(serializers.ModelSerializer):
#     username = serializers.CharField()
#     otp = serializers.CharField(max_length=6)
#     password = serializers.CharField(write_only=True)
    
#     class Meta:
#         model=User
#         fields=['username','otp','password']
        

#     def validate(self, data):
#         user = User.objects.get(username=data['username'], otp=data['otp'])
#         user = authenticate(email=user.email, password=data['password'])
        
#         if not user:
#             raise serializers.ValidationError("Invalid credentials.")
        
#         user.is_active = True
#         user.save()
#         refresh = RefreshToken.for_user(user)

#         return {"message": "User verified successfully.", "refresh": str(refresh),
#             "access": str(refresh.access_token),}
    

class OTPVerifySerializer(serializers.Serializer):
    email = serializers.EmailField()
    otp = serializers.CharField(max_length=6)

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'], otp=data['otp'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or email.")
        user.is_active = True
        # user.otp = None
        user.save()
        refresh = RefreshToken.for_user(user)

        return {"message": "User verified successfully.", "refresh": str(refresh),
            "access": str(refresh.access_token),}
        
    
class ResetPasswordSerializer(serializers.Serializer):
    new_password = serializers.CharField(write_only=True)
    

    def validate(self, data):
        try:
            user = User.objects.get(username=self.request.user.username ,otp=data['otp'])
            print(self.request)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid OTP or email.")

        user.set_password(data['new_password'])
        user.otp = None
        user.save()
        refresh = RefreshToken.for_user(user)
        return {"message": "Password reset successful.","refresh": str(refresh),
            "access": str(refresh.access_token),}
        
        
    
class ForgotPasswordRequestSerializer(serializers.Serializer):
    email = serializers.EmailField()       

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError("No user found with provided name and email.")

        user.generate_otp()
        user.save()

        send_mail(
            subject="Password Reset OTP for Petpooja",
            message=f"Hi {user.name},\n\nYour OTP for resetting password is: {user.otp}",
            from_email="petpooja40@gmail.com",
            recipient_list=[user.email],
            fail_silently=False,
        )

        print('Sending Forgot Password OTP:', user.otp)  # For debug/testing
        return {"message": "OTP sent to registered email."}
    
class RolesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields =['name']
        
        
class ProfileSerializer(serializers.ModelSerializer):
    roles = RolesSerializer(many=True)
    
    class Meta:
        model = User
        fields = ['email', 'name', 'contact', 'image','roles' ]
        
    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            return request.build_absolute_uri(obj.image.url)
        return None
    
    
class UserProfileUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [ 'email', 'name', 'contact']
        read_only_fields = ['email']
        
        
class UpdateProfileImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['image']
        
        
class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields =['name']
        

# class OrderSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Order
#         field = "__all__"
class TerminalSerializerForCounter(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields =["name"]

class CounterSerializer(serializers.ModelSerializer):
    terminal = TerminalSerializerForCounter()

    class Meta:
        model = Counter
        fields = ["terminal"]
        
class ItemsSerializer(serializers.ModelSerializer):
    # item_ingredients = serializers.SerializerMethodField()
    # category = CategorySerializerForItem()
    class Meta:
        model = Item
        fields = ["name", "price"]
        
class OrderItemReadSerializer(serializers.ModelSerializer):
    item = ItemsSerializer()
    class Meta:
        model = OrderItem
        fields = ["item", "quantity"]
        
class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemReadSerializer(many=True, read_only=True)
    # restaurant =RestauranSerializerForOrder()
    # table = TableSerializerForOrder()
    # customer = CustomerSerializer()
    counter = CounterSerializer()
    class Meta:
        model = Order
        fields = [
            "id", "sub_total", "counter",
            "order_items","created_at","updated_at"
        ]
        
class CustomerHistorySerializer(serializers.ModelSerializer):
    orders = serializers.SerializerMethodField()
    class Meta:
        model = Customer
        fields = ["name","contact","email","orders"]
        
    def get_orders(self, obj):
        customer_orders = Order.objects.filter(customer=obj)
        # print(customer_orders)
        serialized_data = OrderSerializer(customer_orders, many=True).data
        return serialized_data
        
    