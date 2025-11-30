class kurs:
    def __init__(self,n,d,t=None):
        self.nomi = n
        self.davomiyligi =d
        if t is None: t = []           
        self.talabalar = t
    def talaba_qoshish(self,b):
        self.talabalar.append(b)
        print(f"Hozirda talabalar soni {len(self.talabalar)} ta")
    def talabar_soni(self):
        return len(self.talabalar)

        
k = kurs("foundation","4-oy")
k.talaba_qoshish("Vali")
k.talaba_qoshish("Ali")
k.talaba_qoshish("Sardor")
print(" umumiy talabar soni" ,k.talabar_soni())