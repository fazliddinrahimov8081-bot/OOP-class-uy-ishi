class Avtomabil:
    def __init__(self,m,y,t):
        self.model = m
        self.yil = y
        self.tezlik = t
    def tezlashtr(self):
        self.tezlik += 10
    def sekinlashtr(self):
        self.tezlik -= 10
    def info(self):
        print(f"Avtomabil modeli {self.model}, yili {self.yil}, tezligi {self.tezlik} km/soat")
        
A = Avtomabil("Malibu",2019,100)
A.tezlashtr()
A.tezlashtr()
A.tezlashtr()
A.sekinlashtr()
A.info()