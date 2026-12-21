# GÖREV 1 | Saldırı Gücünü Hesapla (10 dk)

# Öğrenciden istenen: Saldırı gücünü ve bonusu parametre olarak alan saldiri_hesapla fonksiyonunu oluştur.

# ⭐ Bonus: Bonus, 20'yi geçemesin.

def saldiri_hesapla(saldiri, bonus):
    if bonus > 20:
        bonus = 20
    return saldiri + bonus

print(saldiri_hesapla(50,100))