from django.views.generic import RedirectView
from django.urls import path

from . import views

urlpatterns = [
    path('', views.index),
    path('daftar/', views.daftar_mahasiswa, name='daftar_mahasiswa'),
    path('tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),
    path('edit/<str:nim>/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('hapus/<str:nim>/', views.hapus_mahasiswa, name='hapus_mahasiswa'),
    path('', RedirectView.as_view(url='daftar/')),
]

