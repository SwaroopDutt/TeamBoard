from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['id', 'company_name', 'role', 'api_key', 'created_at']
    list_filter = ['role']
    readonly_fields = ['api_key', 'created_at']
