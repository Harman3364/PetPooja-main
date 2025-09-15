from django.contrib import admin
from .models import OutletType
from .models import Language
from .models import Restaurant
from .models import Terminal
from .models import Floor
from .models import Table
from .models import Counter

# Register your models here.
class OutletTypeAdmin(admin.ModelAdmin):    
    list_display = ('id','title','description',)
admin.site.register(OutletType,OutletTypeAdmin)

class LanguageAdmin(admin.ModelAdmin):    
    list_display = ('id','name',)
admin.site.register(Language,LanguageAdmin)

class RestaurantAdmin(admin.ModelAdmin):    
    list_display = ('id','name','address','contact','email',)
admin.site.register(Restaurant,RestaurantAdmin)

class TerminalAdmin(admin.ModelAdmin):    
    list_display = ('id','name',)
admin.site.register(Terminal,TerminalAdmin)

class FloorAdmin(admin.ModelAdmin):    
    list_display = ('id','name','description','floor_type',)
admin.site.register(Floor,FloorAdmin)

class TableAdmin(admin.ModelAdmin):    
    list_display = ('id','table_number','capacity','floor',)
admin.site.register(Table,TableAdmin)

class CounterAdmin(admin.ModelAdmin):    
    list_display = ('id','restaurant','terminal',)
admin.site.register(Counter,CounterAdmin)