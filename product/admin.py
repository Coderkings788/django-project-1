from django.contrib import admin
from product.models import Pdata

class PdataAdmin(admin.ModelAdmin):
    list=('cname','pname','sname')
admin.site.register(Pdata,PdataAdmin)

# Register your models here.
