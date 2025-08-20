from module import Karyawan, Gaji

name= input ('Name: ')
position =input ('Position: ')
salary= float(input ('Salary: '))

#untuk memanggil class Karyawan
karyawan = Karyawan(name,position,salary)
gaji = Gaji(name,position,salary)

karyawan.info_karyawan()
gaji.kenaikan_gaji()