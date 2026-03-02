from django.contrib import admin
from testapp.models import FilterModel
# Register your models here.

class FilterModelAdmin(admin.ModelAdmin):
    list_display = ['name','emp_id', 'salary','date']
admin.site.register(FilterModel, FilterModelAdmin)
