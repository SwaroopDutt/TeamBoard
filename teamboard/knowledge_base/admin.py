from django.contrib import admin
from .models import APIKey, Query


@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ['id', 'category', 'question']
    list_filter = ['category']
    search_fields = ['question', 'answer']


@admin.register(Query)
class QueryAdmin(admin.ModelAdmin):
    list_display = ['id', 'company', 'search_term', 'result_count', 'query_date']
    list_filter = ['company']
    readonly_fields = ['query_date']
