# GÖREV 1 | Zar Atma Oyunu

# Süre: 10 dakika
# Zorluk: Kolay

# Öğrenciden istenen: zar_at isimli fonksiyon oluştur. Fonksiyon rastgele 1–6 arasında sayı üretsin ve sonucu return ile döndürsün.

# Erken bitiren öğrenciler iki zar atsın ve toplamlarını hesaplasın.

import random

def zar_at(x,y):
    return random.randint(1,6)

zar_1 = zar_at()
zar_2 = zar_at()

print("Birinci Zar:", zar_1)
print("İkinci Zar:", zar_2)
print("Toplam:", (zar_1 + zar_2))