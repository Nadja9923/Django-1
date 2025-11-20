from django.contrib import admin
from .models import Workplace

@admin.register(Workplace)

class WorkplaceAdmin(admin.ModelAdmin):
    list_display = ('table_number,' 'employee', 'additional_info')
    list_filter = ('table_number')
    search_fields = ('employee_username', 'table_number')