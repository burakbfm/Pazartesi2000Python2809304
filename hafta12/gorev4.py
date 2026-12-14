# GÖREV 4 | Savaş Arenası – Üç Tur Hayatta Kal!

# Süre: 17 dakika
# Zorluk: Orta

# Proje Senaryosu
# Oyuncu bir savaş arenasına girmiştir. Düşman üç tur boyunca saldıracaktır.
# Düşmanın her saldırısı rastgele 10–20 hasar verir.

# Sizeden İstenenler:
# - Oyuncunun başlangıç canı 50 olsun.
# - hasar_al fonksiyonunu kullan.
# - Her tur düşman rastgele hasar versin.
# - Oyuncunun kalan canını göster.
# - Can sıfır olursa savaş bitsin.
# - Üç tur hayatta kalırsa oyuncu kazansın.

import random

can = 50

def hasar_al(can,hasar):
    return can - hasar

print("====== SAVAŞ ARENASI ======")
print("----- Mevcut Can:",can,"-----")
for tur in range(1,4):
    hasar = random.randint(10,20)
    can = hasar_al(can,hasar)
    print("====== Tur:", tur, "======")
    print("Alınan Hasar:", hasar)
    print("Kalan Can:", can)
    print("--------------------")


# ⭐ Bonus – Savaş Sonunda Puan Kazan

# İstenen: Oyuncu üç tur hayatta kalırsa 100 puan kazansın. Kaybederse 0 puan alsın.