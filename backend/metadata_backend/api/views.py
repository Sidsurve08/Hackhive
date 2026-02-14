from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
import os
import mimetypes
from .models import UploadedFile, MetadataReport
from .utils.image_metadata import extract_image_metadata, remove_image_metadata
from .utils.pdf_metadata import extract_pdf_metadata, remove_pdf_metadata
from .utils.docx_metadata import extract_docx_metadata, remove_docx_metadata

@api_view(['POST'])
def upload_file(request):
    """
    Handle file upload and metadata extraction
    """
    if 'file' not in request.FILES:
        return Response(
            {'error': 'No file provided'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    uploaded_file = request.FILES['file']
    file_extension = os.path.splitext(uploaded_file.name)[1].lower()
    
    # Validate file type
    allowed_extensions = ['.pdf', '.doc', '.docx', '.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
    if file_extension not in allowed_extensions:
        return Response(
            {'error': f'File type {file_extension} not supported'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Save uploaded file
        file_instance = UploadedFile.objects.create(
            file=uploaded_file,
            original_filename=uploaded_file.name,
            file_type=file_extension,
            file_size=uploaded_file.size
        )
        
        file_path = file_instance.file.path
        
        # Extract metadata based on file type
        metadata = {}
        
        if file_extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']:
            metadata = extract_image_metadata(file_path)
        elif file_extension == '.pdf':
            metadata = extract_pdf_metadata(file_path)
        elif file_extension in ['.docx']:
            metadata = extract_docx_metadata(file_path)
        else:
            metadata = {'message': 'Metadata extraction not implemented for this file type'}
        
        # Clean metadata - filter out None values for cleaner response
        cleaned_metadata = {k: v for k, v in metadata.items() if v not in [None, '', {}, []]}
        
        # Create metadata report
        metadata_report = MetadataReport.objects.create(
            uploaded_file=file_instance,
            metadata_found=cleaned_metadata
        )
        
        # Prepare response
        response_data = {
            'success': True,
            'file_id': file_instance.id,
            'filename': uploaded_file.name,
            'file_type': file_extension,
            'file_size': uploaded_file.size,
            'metadata': cleaned_metadata,
            'has_sensitive_data': check_for_sensitive_data(cleaned_metadata)
        }
        
        return Response(response_data, status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response(
            {'error': f'Error processing file: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['POST'])
def remove_metadata(request):
    """
    Remove metadata from uploaded file and provide download link
    """
    file_id = request.data.get('file_id')
    
    if not file_id:
        return Response(
            {'error': 'No file_id provided'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        file_instance = UploadedFile.objects.get(id=file_id)
        file_path = file_instance.file.path
        file_extension = file_instance.file_type
        
        # Create cleaned files directory if it doesn't exist
        os.makedirs(settings.CLEANED_FILES_DIR, exist_ok=True)
        
        # Generate output filename
        base_name = os.path.splitext(file_instance.original_filename)[0]
        cleaned_filename = f"{base_name}_cleaned{file_extension}"
        output_path = os.path.join(settings.CLEANED_FILES_DIR, cleaned_filename)
        
        # Remove metadata based on file type
        success = False
        
        if file_extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']:
            success = remove_image_metadata(file_path, output_path)
        elif file_extension == '.pdf':
            success = remove_pdf_metadata(file_path, output_path)
        elif file_extension in ['.docx']:
            success = remove_docx_metadata(file_path, output_path)
        
        if success:
            # Update metadata report with cleaned file path
            metadata_report = MetadataReport.objects.filter(uploaded_file=file_instance).first()
            if metadata_report:
                metadata_report.cleaned_file_path = output_path
                metadata_report.save()
            
            return Response({
                'success': True,
                'message': 'Metadata removed successfully',
                'download_filename': cleaned_filename,
                'download_url': f'/api/download/{file_id}/'
            }, status=status.HTTP_200_OK)
        else:
            return Response(
                {'error': 'Failed to remove metadata'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    except UploadedFile.DoesNotExist:
        return Response(
            {'error': 'File not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'error': f'Error removing metadata: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
def download_cleaned_file(request, file_id):
    """
    Download cleaned file without metadata
    """
    try:
        file_instance = UploadedFile.objects.get(id=file_id)
        metadata_report = MetadataReport.objects.filter(uploaded_file=file_instance).first()
        
        if not metadata_report or not metadata_report.cleaned_file_path:
            return Response(
                {'error': 'Cleaned file not found. Please remove metadata first.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        from django.http import FileResponse
        
        cleaned_file_path = metadata_report.cleaned_file_path
        
        if os.path.exists(cleaned_file_path):
            response = FileResponse(open(cleaned_file_path, 'rb'))
            response['Content-Disposition'] = f'attachment; filename="{os.path.basename(cleaned_file_path)}"'
            return response
        else:
            return Response(
                {'error': 'Cleaned file not found on server'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    except UploadedFile.DoesNotExist:
        return Response(
            {'error': 'File not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'error': f'Error downloading file: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

def check_for_sensitive_data(metadata):
    """
    Check if metadata contains sensitive information
    """
    sensitive_fields = [
        'gps_coordinates', 'author', 'device_info', 'software_info',
        'last_modified_by', 'creator', 'producer'
    ]
    
    for field in sensitive_fields:
        if field in metadata and metadata[field]:
            return True
    
    return False