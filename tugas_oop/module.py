class Karyawan():
    def __init__(self,name,position,salary):
        self.name = name
        self.position = position.lower()
        self.__salary = salary

    def info_karyawan(self):
        print(f"Karyawan bernama {self.name} dengan position {self.position.upper()} dan memiliki gaji sebesar {self.__salary:,.2f} ")
    
    def get_gaji(self):
        return self.__salary

    def set_gaji(self, new_salary): 
        self.__salary = new_salary

class Gaji(Karyawan):
    #create dictionary
    kenaikan = {
        "it": 10,
        "direktur": 20,
        "hr": 5
    }

    def kenaikan_gaji(self):
            persen = self.kenaikan.get(self.position, 0)
            if persen > 0:
                new_salary = self.get_gaji() * (1 + persen/100)
                print(f"Karyawan bernama {self.name} dengan posisi {self.position.upper()} "
                    f"mendapat kenaikan gaji sebesar {persen}% menjadi {new_salary:,.2f}")
            else:
                print(f"Karyawan bernama {self.name} dengan posisi {self.position.upper()} "
                    f"tidak mendapatkan kenaikan gaji")