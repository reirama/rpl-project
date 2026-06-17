from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .models import Mahasiswa


def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)


@login_required(login_url='/accounts/login/')
def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})


@login_required(login_url='/accounts/login/')
def tambah_mahasiswa(request):
    if request.method == 'POST':
        nim = request.POST.get('nim', '').strip()
        nama = request.POST.get('nama', '').strip()
        programstudi = request.POST.get('programstudi', '').strip()
        angkatan = request.POST.get('angkatan', '').strip()

        Mahasiswa.objects.create(
            nim=nim,
            nama=nama,
            programstudi=programstudi,
            angkatan=int(angkatan) if angkatan else 2025,
        )
        return redirect('daftar_mahasiswa')

    return render(
        request,
        'mahasiswa/form_mahasiswa.html',
        {
            'mode': 'tambah',
            'mahasiswa': None,
        },
    )


@login_required(login_url='/accounts/login/')
def edit_mahasiswa(request, nim):
    # 'nim' di sini adalah NIM lama yang diambil dari URL template
    mahasiswa = get_object_or_404(Mahasiswa, nim=nim)

    if request.method == 'POST':
        nim_baru = request.POST.get('nim', '').strip()
        nama_baru = request.POST.get('nama', '').strip()
        prodi_baru = request.POST.get('programstudi', '').strip()
        angkatan_baru = request.POST.get('angkatan', '').strip()

        # JIKA NIM TERNYATA DIUBAH OLEH USER
        if nim_baru != mahasiswa.nim:
            # 1. Hapus data dengan NIM yang lama dari database
            mahasiswa.delete()
            # 2. Buat objek baru menggunakan NIM yang baru
            mahasiswa = Mahasiswa(nim=nim_baru)

        # Masukkan data sisa lainnya
        mahasiswa.nama = nama_baru
        mahasiswa.programstudi = prodi_baru
        mahasiswa.angkatan = int(angkatan_baru) if angkatan_baru else mahasiswa.angkatan
        
        # Simpan perubahan
        mahasiswa.save()
        return redirect('daftar_mahasiswa')

    return render(
        request,
        'mahasiswa/form_mahasiswa.html',
        {
            'mode': 'edit',
            'mahasiswa': mahasiswa,
        },
    )

@login_required(login_url='/accounts/login/')
def hapus_mahasiswa(request, nim):
    if request.method != 'POST':
        return redirect(reverse('daftar_mahasiswa'))

    mahasiswa = get_object_or_404(Mahasiswa, nim=nim)
    mahasiswa.delete()
    return redirect('daftar_mahasiswa')

