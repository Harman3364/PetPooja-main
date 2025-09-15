from django.db import models
from accounts.models import User

# Create your models here.

class OutletType(models.Model):
    title = models.CharField(max_length=50)
    description = models.CharField(max_length=100)
    image = models.ImageField(
        upload_to='media/outletType',
        null=True,
        blank=True
    )
    
class Language(models.Model):
    name = models.CharField(max_length=50)


class Restaurant(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200) 
    contact = models.CharField(max_length=15,unique=True)
    logo = models.ImageField(
        upload_to ='media/RestaurantLogo',
        null = True,
        blank = True
    )
    outletType = models.ForeignKey(OutletType, on_delete=models.CASCADE)
    email = models.EmailField(unique=True)
    GSTIN = models.CharField(max_length=20,null=True)
    prefferedLanguage = models.ForeignKey(Language, on_delete=models.CASCADE)
    employees = models.ManyToManyField(User)
    
class Terminal(models.Model):
    name = models.CharField(max_length=50)
    
class Counter(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    terminal = models.ForeignKey(Terminal, on_delete=models.CASCADE)
  
FLOOR_TYPES = [
        ("AC", "AC"),
        ("NON_AC", "Non-AC"),
        ("OPEN_AIR", "Open Air / Rooftop"),
        ("VIP", "VIP / Lounge"),
        ("SMOKING", "Smoking Zone"),
    ]  
class Floor(models.Model):
    floor_type = models.CharField(max_length=20, choices=FLOOR_TYPES, default="NON_AC")
    restaurant = models.ForeignKey("Restaurant", on_delete=models.CASCADE, related_name="floors")
    name = models.CharField(max_length=100)  # e.g. Ground Floor, 1st Floor
    description = models.TextField(blank=True, null=True)  # optional (VIP floor, Terrace, etc.)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"

class Table(models.Model):
    floor = models.ForeignKey(Floor, on_delete=models.CASCADE, related_name="tables")
    table_number = models.CharField(max_length=50)   # e.g. T1, T2
    capacity = models.IntegerField()                 # no. of seats
    is_available = models.BooleanField(default=True) # Available / Occupied
    # qr_code = models.ImageField(upload_to="table_qrcodes/", blank=True, null=True)  # optional
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.floor.name} - Table {self.table_number}"

    