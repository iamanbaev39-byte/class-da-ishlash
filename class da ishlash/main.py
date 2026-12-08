class Ota:
    def __init__(self):
        self.ota = "ota"

class Ugil(Ota):
    def __init__(self):
        Ota.__init__(self)
        self.ugil = "ugil"

class Nevara(Ugil):
    def __init__(self):
        Ugil.__init__(self)
        self.nevara = "nevara"

n = Nevara()
print(n.ota, n.ugil, n.nevara)

class Hayvon:
    def ovoz(self):
        return "Hayvon ovozi"

class Mushuk(Hayvon):
    def ovoz(self):
        return "Miyov"

class Bobomushuk(Mushuk):
    pass

m = Bobomushuk()
print(m.ovoz())

class Bino:
    def __init__(self):
        self.xona = 5

class Uy(Bino):
    def __init__(self):
        Bino.__init__(self)
        self.qavat = 3

class Xovli(Uy):
    def __init__(self):
        Uy.__init__(self)
        self.bog = "mavjud"

x = Xovli()
print(x.xona, x.qavat, x.bog)

class Transport:
    def yurish(self):
        return "Harakatlanmoqda"

class Avtomobil(Transport):
    def yoruglik(self):
        return "Faralar yoqildi"

class ElektroAvto(Avtomobil):
    def quvvat(self):
        return "Elektr bilan zaryadlanuvchi"

a = ElektroAvto()
print(a.yurish())
print(a.yoruglik())
print(a.quvvat())

class Xodim:
    def __init__(self, ism):
        self.ism = ism

class Menejer(Xodim):
    def __init__(self, ism, bolim):
        Xodim.__init__(self, ism)
        self.bolim = bolim

class Direktor(Menejer):
    def __init__(self, ism, bolim, kompaniya):
        Menejer.__init__(self, ism, bolim)
        self.kompaniya = kompaniya

d = Direktor("Ali", "IT", "Google")
print(d.ism, d.bolim, d.kompaniya)

class Odam:
    def gapirish(self):
        return "Men odamman"

class Talaba(Odam):
    def oqish(self):
        return "Men o'qiyman"

class Dasturchi(Talaba):
    def dastur(self):
        return "Men dastur yozaman"

dasturchi = Dasturchi()
print(dasturchi.gapirish())
print(dasturchi.oqish())
print(dasturchi.dastur())

class Telefon:
    def __init__(self):
        self.boglanish = "Signal bor"

class Smartfon(Telefon):
    def __init__(self):
        Telefon.__init__(self)
        self.tizim = "Android"

class Iphone(Smartfon):
    def __init__(self):
        Smartfon.__init__(self)
        self.brend = "Apple"

telefon = Iphone()
print(telefon.boglanish, telefon.tizim, telefon.brend)

class Oquvchi:
    def __init__(self):
        self.daraja = "Talaba"

class Magistr(Oquvchi):
    def __init__(self):
        Oquvchi.__init__(self)
        self.daraja += " + magistr"

class Doktorant(Magistr):
    def __init__(self):
        Magistr.__init__(self)
        self.daraja += " + doktorant"

doktorant = Doktorant()
print(doktorant.daraja)

class Frukt:
    def __init__(self):
        self.tabiiy = True

class Olma(Frukt):
    def __init__(self):
        Frukt.__init__(self)
        self.rang = "qizil"

class YashilOlma(Olma):
    def __init__(self):
        Olma.__init__(self)
        self.rang = "yashil"

olma = YashilOlma()
print(olma.tabiiy, olma.rang)

class Avlod:
    def __init__(self):
        self.avlod = "bobolar"

class Ota(Avlod):
    def __init__(self):
        Avlod.__init__(self)
        self.avlod = "ota"

class Ugil(Ota):
    def __init__(self):
        Ota.__init__(self)
        self.avlod = "ugil"

class Nevara(Ugil):
    def __init__(self):
        Ugil.__init__(self)
        self.avlod = "nevara"

nevara = Nevara()
print(nevara.avlod)
