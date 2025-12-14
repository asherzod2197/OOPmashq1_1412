# 1
class Kalkulyator:
    versiya_nomi = "1.0"

    @staticmethod
    def qosh(a, b):
        return a + b

    @staticmethod
    def ayir(a, b):
        return a - b

    @staticmethod
    def kopaytir(a, b):
        return a * b

    @classmethod
    def versiya(cls):
        return cls.versiya_nomi

kal = Kalkulyator()

print(kal.qosh(5, 3))   
print(kal.ayir(10, 4))
print(kal.kopaytir(2, 6)) 
print(kal.versiya())      



# 2
class Vaqt:
    def __init__(self, soat, minut, sekund):
        self.soat = soat
        self.minut = minut
        self.sekund = sekund

    def vaqt_korsat(self):
        return f"{self.soat:02d}:{self.minut:02d}:{self.sekund:02d}"

    def sekund_qosh(self, s):
        self.sekund += s
        self.minut += self.sekund // 60
        self.sekund %= 60
        self.soat += self.minut // 60
        self.minut %= 60
        self.soat %= 24


vaqt1 = Vaqt(12, 59, 50)

print(vaqt1.vaqt_korsat())  
vaqt1.sekund_qosh(15)
print(vaqt1.vaqt_korsat()) 
