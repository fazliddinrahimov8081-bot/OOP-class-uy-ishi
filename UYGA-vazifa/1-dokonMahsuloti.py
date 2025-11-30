class mahsulot:
    def __init__(self,n,na,m):
        self.nom = n
        self.narxi = na
        self.miqdor = m

    def sotib_ol(self,son):
        if son <= self.miqdor:
            self.miqdor-=son
            print(f"{son} dona sotildi")
        else:
            print("Mahsulot yetarli emas!")
    def qolgan_miqdor(self):
        return self.miqdor    

    
m = mahsulot("fanta",10000,20)
m.sotib_ol(12)
m.sotib_ol(6)
print("qolgan mahsulotlar soni",m.qolgan_miqdor(),"dona")