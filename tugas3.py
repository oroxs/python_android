nama = input('Nama: ')
kota = input('Kota: ')
jabatan = input('Jabatan: ')
gaji = input('Gaji: ')
def karyawan(nama,kota,jabatan,gaji):
    return {"Nama": nama,"Kota":kota, "Jabatan":jabatan, "Gaji": gaji}
print(karyawan (nama,kota,jabatan,gaji))