from django.contrib import admin
from .models import Author


class AuthorAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'created_at']
    search_fields = ['id', 'first_name', 'last_name', 'email', 'other_names', 'about']
    list_filter = ['created_at', 'updated_at']
    readonly_fields = ['id', 'created_at', 'updated_at']
admin.site.register(Author, AuthorAdmin)