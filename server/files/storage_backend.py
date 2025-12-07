import os
import boto3
from botocore.exceptions import ClientError
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from storages.backends.s3boto3 import S3Boto3Storage


class FileStorage:
    """Handles file storage with S3 and local fallback"""
    
    @staticmethod
    def check_s3_credentials():
        """Check if S3 credentials are available"""
        return settings.USE_S3
    
    @staticmethod
    def upload_to_s3(file_content, file_name, content_type):
        """Upload file to S3"""
        try:
            s3_client = boto3.client(
                's3',
                aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
                region_name=settings.AWS_S3_REGION_NAME
            )
            
            s3_client.put_object(
                Bucket=settings.AWS_STORAGE_BUCKET_NAME,
                Key=file_name,
                Body=file_content,
                ContentType=content_type
            )
            return True
        except ClientError as e:
            print(f"Error uploading to S3: {e}")
            return False
    
    @staticmethod
    def download_from_s3(file_name):
        """Download file from S3 and return file path"""
        try:
            s3_client = boto3.client(
                's3',
                aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
                region_name=settings.AWS_S3_REGION_NAME
            )
            
            response = s3_client.get_object(
                Bucket=settings.AWS_STORAGE_BUCKET_NAME,
                Key=file_name
            )
            
            # Save to temporary local file
            import tempfile
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file_name)[1])
            temp_file.write(response['Body'].read())
            temp_file.close()
            
            return temp_file.name
        except ClientError as e:
            print(f"Error downloading from S3: {e}")
            raise
    
    @staticmethod
    def upload_file(file, file_name, storage_type='local'):
        """Upload file to storage (S3 or local)"""
        if FileStorage.check_s3_credentials() and storage_type == 's3':
            file_content = file.read()
            file.seek(0)  # Reset file pointer
            
            success = FileStorage.upload_to_s3(
                file_content,
                file_name,
                file.content_type if hasattr(file, 'content_type') else 'application/octet-stream'
            )
            return success
        else:
            # Local storage handled by Django's file field
            return True
    
    @staticmethod
    def get_file_path(file_obj, file_name):
        """Get file path for download"""
        if file_obj.storage_type == 's3':
            return FileStorage.download_from_s3(file_name)
        else:
            if file_obj.file_field and file_obj.file_field.path:
                return file_obj.file_field.path
            elif file_obj.path:
                return file_obj.path
            else:
                raise FileNotFoundError(f"File path not found for {file_name}")


