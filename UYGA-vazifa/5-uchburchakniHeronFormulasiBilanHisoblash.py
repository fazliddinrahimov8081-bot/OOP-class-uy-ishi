import math
class uchburchak:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c
    def perimetr(self):
        return self.a + self.b + self.c
    def maydon(self):
        p = (self.a + self.b + self.c) / 2
        s = math.sqrt(p*(p-self.a)*(p-self.b)*(p-self.c))
        return s
u = uchburchak(3,4,5)
print("Perimetr:", u.perimetr())
print("Maydon:", u.maydon())