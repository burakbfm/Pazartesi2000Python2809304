# GÖREV 1 | Üç Tahmin Hakkı

# Süre: 15 dakika
# Zorluk: Orta

# Öğrenciden istenen: Önceki derste geliştirilen sayı tahmin oyununa üç tahmin hakkı ekle. Oyuncu doğru tahmin ederse oyun bitsin.

import random

def kontrol(tahmin, gizli):
    return tahmin == gizli

gizli = random.randint(1,10)
kazandi = False

for hak in range(1,4):
    tahmin = int(input("Tahminin: "))

    if kontrol(tahmin,gizli):
        print("Tebrikler Kazandınız!")
        kazandi = True
        break # eğer bir döngü varsa ve o döngü kendi içinde break ile karşılaşırsa ne olursa olsun döngü kırılır.
    else:
        print("Yanlış Tahmin!")

if not kazandi:
    print("Kaytbettin, Sayı:", gizli)
