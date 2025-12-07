from django.contrib import admin
from .models import File


@admin.register(File)
class FileAdmin(admin.ModelAdmin):
    list_display = ['_name', 'user', 'size', 'file_type', 'storage_type', 'created_at']
    list_filter = ['storage_type', 'file_type', 'created_at']
    search_fields = ['_name', 'user']


