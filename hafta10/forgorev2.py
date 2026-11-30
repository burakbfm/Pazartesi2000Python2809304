# GÖREV 2 | Oyuna Puan Sistemi Ekle

# Süre: 12 dakika
# Zorluk: Orta

# Öğrenciden istenen: Sayı tahmin oyununa puan sistemi ekle.

# İlk denemede doğru tahmin: 30 puan
# İkinci denemede doğru tahmin: 20 puan
# Üçüncü denemede doğru tahmin: 10 puan

# Bilemezse: 0 puan

# Puanı hesaplamak için fonksiyon kullanılmalı.

import random


def puan_hesapla(hak):
    return (4- hak) * 10

gizli = random.randint(1,10)
puan = 0

for hak in range(1,4):
    tahmin = int(input("Tahminin: "))

    if tahmin == gizli:
        puan = puan_hesapla(hak)
        print("Doğru Tahmin!")
        break
    elif tahmin > gizli:
        print("Biraz daha aşşağı in")
    else:
        print("Biraz daha yukarı çık")

    print("Yanlış Tahmin")

print("Toplam Puan: ", puan)