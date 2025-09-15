from django.contrib import admin
from .models import User
from.models import Customer
from .models import Role
# Register your models here.
class RoleAdmin(admin.ModelAdmin):
    list_display = ('id','name',)
admin.site.register(Role,RoleAdmin)

class UserAdmin(admin.ModelAdmin):    
    list_display = ('id','name','username','email',)
admin.site.register(User,UserAdmin)


class CustomerAdmin(admin.ModelAdmin):   
    list_display = ('id','name','contact','email',)
admin.site.register(Customer,CustomerAdmin)

