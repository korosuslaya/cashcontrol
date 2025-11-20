from django.contrib import admin
from .models import Category, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'icon_key', 'is_default', 'owner', 'created_at']
    list_filter = ['type', 'is_default']
    search_fields = ['name']


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ['id', 'owner', 'category', 'amount', 'type', 'occurred_at']
    list_filter = ['type', 'occurred_at']
    search_fields = ['description', 'owner__username']
    date_hierarchy = 'occurred_at'
