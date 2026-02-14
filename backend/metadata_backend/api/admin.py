from django.contrib import admin
from .models import UploadedFile, MetadataReport

@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ('original_filename', 'file_type', 'file_size', 'uploaded_at')
    list_filter = ('file_type', 'uploaded_at')
    search_fields = ('original_filename',)

@admin.register(MetadataReport)
class MetadataReportAdmin(admin.ModelAdmin):
    list_display = ('uploaded_file', 'created_at')
    list_filter = ('created_at',)