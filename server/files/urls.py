from django.urls import path
from . import views

urlpatterns = [
    path('getList', views.get_file_list, name='get_file_list'),
    path('upload', views.upload_file, name='upload_file'),
    path('download/<str:_fileName>', views.download_file, name='download_file'),
]


