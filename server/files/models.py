import uuid
from django.db import models
from django.utils import timezone


class File(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    _name = models.CharField(max_length=255, unique=True, db_column='name')
    size = models.BigIntegerField()
    file_type = models.CharField(max_length=100)
    user = models.CharField(max_length=255, default='Unknown User')
    path = models.CharField(max_length=500, blank=True, null=True)
    storage_type = models.CharField(max_length=50, default='local')  # 'local' or 's3'
    file_field = models.FileField(upload_to='files/', blank=True, null=True)
    schema_version = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'files'
        ordering = ['-created_at']

    def __str__(self):
        return self._name


