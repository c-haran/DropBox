import os
import tempfile
from django.http import HttpResponse, FileResponse, JsonResponse
from django.conf import settings
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import File
from .serializers import FileSerializer, FileListSerializer
from .storage_backend import FileStorage
from django.core.exceptions import ValidationError


@api_view(['GET'])
def get_file_list(request):
    """
    Get the list of all files stored in the database.
    """
    try:
        files = File.objects.all()
        serializer = FileListSerializer(files, many=True)
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'success': False,
            'type': 'ServerError',
            'error': str(e)
        }, status=status.HTTP_200_OK)


@api_view(['POST'])
def upload_file(request):
    """
    Upload a file and store metadata in the database.
    """
    if 'file' not in request.FILES:
        return Response({
            'success': False,
            'type': 'PayloadError',
            'error': 'User sent bad request without file'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    uploaded_file = request.FILES['file']
    file_name = uploaded_file.name
    
    # Validate file type
    file_ext = os.path.splitext(file_name)[1][1:].lower()
    if file_ext not in settings.ALLOWED_FILE_TYPES:
        return Response({
            'success': False,
            'type': 'ValidationError',
            'error': f'File type {file_ext} not allowed. Allowed types: {", ".join(settings.ALLOWED_FILE_TYPES)}'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Validate file size
    if uploaded_file.size > settings.MAX_UPLOAD_SIZE:
        return Response({
            'success': False,
            'type': 'ValidationError',
            'error': f'File size exceeds maximum allowed size of {settings.MAX_UPLOAD_SIZE / (1024*1024)}MB'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        # Check if file already exists
        existing_file = File.objects.filter(_name=file_name).first()
        if existing_file:
            return Response({
                'success': False,
                'type': 'User Error',
                'error': f'File already Stored - {file_name}'
            }, status=status.HTTP_200_OK)
        
        # Determine storage type
        use_s3 = FileStorage.check_s3_credentials()
        storage_type = 's3' if use_s3 else 'local'
        
        # Prepare file metadata
        file_metadata = {
            '_name': file_name,
            'size': uploaded_file.size,
            'file_type': uploaded_file.content_type or 'application/octet-stream',
            'user': request.data.get('user', 'Unknown User'),
            'storage_type': storage_type,
            'schema_version': 1,
        }
        
        # Upload to S3 if configured, otherwise save locally
        if use_s3:
            success = FileStorage.upload_to_s3(
                uploaded_file.read(),
                file_name,
                uploaded_file.content_type or 'application/octet-stream'
            )
            if not success:
                storage_type = 'local'
                file_metadata['storage_type'] = 'local'
        
        # Save file to local storage (for local storage or as backup)
        if storage_type == 'local' or not use_s3:
            file_metadata['file_field'] = uploaded_file
        
        # Create file record
        file_obj = File(**file_metadata)
        if storage_type == 'local' or not use_s3:
            file_obj.file_field.save(file_name, uploaded_file, save=False)
        
        file_obj.save()
        
        serializer = FileSerializer(file_obj)
        return Response({
            'success': True,
            'data': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        # Clean up uploaded file if there was an error
        if 'file_obj' in locals() and file_obj.file_field:
            try:
                file_obj.file_field.delete(save=False)
            except:
                pass
        
        return Response({
            'success': False,
            'type': 'ServerError',
            'error': str(e)
        }, status=status.HTTP_200_OK)


@api_view(['GET'])
def download_file(request, _fileName):
    """
    Download a file by its file name.
    """
    try:
        file_obj = File.objects.filter(_name=_fileName).first()
        
        if not file_obj:
            return Response({
                'success': False,
                'type': 'SearchError',
                'error': f'cannot find fileName in DB {_fileName}'
            }, status=status.HTTP_200_OK)
        
        # Get file path based on storage type
        try:
            file_path = FileStorage.get_file_path(file_obj, file_obj._name)
            is_temp_file = file_obj.storage_type == 's3'
            
            # Read file and prepare response
            if os.path.exists(file_path):
                file_handle = open(file_path, 'rb')
                
                # Create a custom file-like object that cleans up temp files
                if is_temp_file:
                    class TempFileWrapper:
                        def __init__(self, file_handle, file_path):
                            self.file_handle = file_handle
                            self.file_path = file_path
                        
                        def read(self, size=-1):
                            return self.file_handle.read(size)
                        
                        def close(self):
                            self.file_handle.close()
                            try:
                                if os.path.exists(self.file_path):
                                    os.unlink(self.file_path)
                            except Exception as e:
                                print(f"Error cleaning up temp file: {e}")
                        
                        def __enter__(self):
                            return self
                        
                        def __exit__(self, *args):
                            self.close()
                    
                    file_wrapper = TempFileWrapper(file_handle, file_path)
                    response = FileResponse(file_wrapper, content_type=file_obj.file_type)
                else:
                    response = FileResponse(file_handle, content_type=file_obj.file_type)
                
                response['Content-Disposition'] = f'attachment; filename="{file_obj._name}"'
                return response
            else:
                return Response({
                    'success': False,
                    'type': 'ServerError',
                    'error': f'File Not found on Server {_fileName}'
                }, status=status.HTTP_200_OK)
                
        except FileNotFoundError as e:
            return Response({
                'success': False,
                'type': 'ServerError',
                'error': str(e)
            }, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({
                'success': False,
                'type': 'ServerError',
                'error': str(e)
            }, status=status.HTTP_200_OK)
            
    except Exception as e:
        return Response({
            'success': False,
            'type': 'ServerError',
            'error': str(e)
        }, status=status.HTTP_200_OK)

