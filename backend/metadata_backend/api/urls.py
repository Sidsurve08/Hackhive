from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_file, name='upload_file'),
    path('remove-metadata/', views.remove_metadata, name='remove_metadata'),
    path('download/<int:file_id>/', views.download_cleaned_file, name='download_cleaned_file'),
]