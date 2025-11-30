class Kitob:
    def __init__(self,n,m):
        self.nomi = n
        self.muallifi = m
class Kutubxona:
    def __init__(self):
        self.kitoblar = []
    def kitob_qoshish(self,kitob):
        self.kitoblar.append(kitob)
    def qidirish(self, nom):
        for kitob in self.kitoblar:
            if kitob.nomi == nom:
                return kitob
        return None
    
k = Kutubxona()
k1 = Kitob("Men","Fotih Duman")
k2 = Kitob("Sariq devni minib","Xudoyberdi To'xtaboyev")
k3 = Kitob("Boburnoma","Zahiriddin Muhammad Bobur")
k.kitob_qoshish(k1)
k.kitob_qoshish(k2)
k.kitob_qoshish(k3)
natija = k.qidirish("Men")
if natija:
    print("Topildi:",natija.nomi,'-',natija.muallifi)
else:
    print("Kitob topilmadi!")