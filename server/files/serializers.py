from rest_framework import serializers
from .models import File


class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = ['uuid', '_name', 'size', 'file_type', 'user', 'storage_type', 'schema_version', 'created_at', 'updated_at']
        read_only_fields = ['uuid', 'storage_type', 'schema_version', 'created_at', 'updated_at']


class FileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = File
        fields = ['uuid', '_name', 'size', 'file_type', 'user', 'storage_type', 'schema_version', 'updated_at']


