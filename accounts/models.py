from django.db import models
import random
from django.contrib.auth.models import PermissionsMixin , AbstractBaseUser,BaseUserManager,Permission

# Create your models here.

class Role(models.Model):
    name = models.CharField(max_length=50)
    Permissions =models.ManyToManyField(Permission)
        
class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email address is required")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        
        return self.create_user(email, password, **extra_fields)

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True,null=True)
    contact = models.CharField(max_length=15,unique=True)

class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=255)
    username = models.CharField(max_length=100,unique=True)
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=50)
    image = models.ImageField(upload_to='media/profile_image', blank=True, null=True)
    is_active = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    # is_restaurant_admin = models.BooleanField(default=False)
    # is_employee = models.BooleanField(default=False)
    roles = models.ManyToManyField(Role)
    otp = models.CharField(max_length=6, blank=True, null=True)
    
    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.email
    
    
    def generate_otp(self):
        self.otp = f"{random.randint(100000, 999999)}"
        self.save()
    
class Address(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    street = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100, default="India")
    postal_code = models.CharField(max_length=20)
    landmark = models.CharField(max_length=255, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    is_primary = models.BooleanField(default=False)  # useful for default shipping/billing
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.street}, {self.city}, {self.state}, {self.country}"