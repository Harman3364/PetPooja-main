from django.contrib import admin
from.models import MeasurementCategory,MeasurementType
# Register your models here.


class MeasurementCategoryAdmin(admin.ModelAdmin):    
    list_display = ('id','name','description',)
admin.site.register(MeasurementCategory,MeasurementCategoryAdmin)


class MeasurementTypeAdmin(admin.ModelAdmin):    
    list_display = ('id','name','unit',)
admin.site.register(MeasurementType,MeasurementTypeAdmin)
