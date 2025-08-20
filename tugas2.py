nama = input("Masukkan nama Anda: ")
kota = input("Masukan kota Anda: ")
gaji = float(input("Masukan gaji Anda: "))

pajak = 2.5/100
gaji_bersih = gaji - (gaji * pajak)

print(f"Nama saya {nama}, saya tinggal di kota {kota}. Penghasilan saya sebesar Rp. {gaji_bersih:,.2f}.")