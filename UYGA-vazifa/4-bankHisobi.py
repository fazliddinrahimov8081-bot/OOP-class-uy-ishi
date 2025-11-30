class Bank_hisobi:
    def __init__(self,i,b=0):
        self.ism = i
        self.balans = b
    def deposit(self,summa):
        self.balans += summa
    def yechib_ol(self,summa):
        if  summa <= self.balans:
            self.balans-=summa
            print(f"{summa} so'm yechildi. ")
        else:
            print("Mablag' yetarli emas!")
    def hisob(self):
        return self.balans
b = Bank_hisobi("Humo",0)
b.deposit(1000)
b.yechib_ol(400)
print("hisobdagi balans",b.hisob(),"so'm")