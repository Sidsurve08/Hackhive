from django.db import models

class UploadedFile(models.Model):
    """Model to track uploaded files"""
    file = models.FileField(upload_to='uploads/')
    original_filename = models.CharField(max_length=255)
    file_type = models.CharField(max_length=50)
    file_size = models.IntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.original_filename

class MetadataReport(models.Model):
    """Model to store metadata extraction reports"""
    uploaded_file = models.ForeignKey(UploadedFile, on_delete=models.CASCADE, related_name='metadata_reports')
    metadata_found = models.JSONField()
    cleaned_file_path = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Report for {self.uploaded_file.original_filename}"