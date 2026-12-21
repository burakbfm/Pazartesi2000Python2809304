# GÖREV 2 | Üç Turluk Savaş (15 dk)

# Öğrenciden istenen: Oyuncu düşmana üç tur boyunca 15 hasar versin. Düşman yenildiğinde döngü sona ersin.

# for döngüsü kullanılacak for tur in range(1,4:)
# hasarı 10-20 arası rastgele random ile alın
# ⭐ Bonus: Oyuncu üç turda düşmanı yenemezse "Düşman kaçtı!" mesajı göster.

import random
def saldir(can,hasar):
    return max(can-hasar,0)

dusman_can = 40


for tur in range(1,4):

    verilen_hasar = random.randint(10,20)
    dusman_can = saldir(dusman_can,verilen_hasar)

    print("Tur:", tur)
    print("Verilen Hasar:", verilen_hasar)
    print("Düşmanın Canı:", dusman_can)
    print("==============")
    if dusman_can == 0:
        print("Kazandın!")
        break

if dusman_can > 0:
    print("Düşman KAÇTI! | Düşmanın Kalan Canı:", dusman_can)