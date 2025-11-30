class kitob:
    def __init__(self,n,m,s):
        self.nomi = n
        self.muallifi = m
        self.sahifa_soni = s
    def qisqacha(self):
        return f"kitob nomi - {self.nomi} - {self.muallifi} tomonidan yozilgan, - {self.sahifa_soni} sahifa"
    def katta_kitobmi(self):
        return self.sahifa_soni > 300
    
        
k = kitob ("Men","Fotih Duman",305)
print(k.katta_kitobmi())
print(k.qisqacha())