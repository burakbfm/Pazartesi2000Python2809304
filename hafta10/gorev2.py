# GÖREV 2 | Sayıyı Tahmin Et!

# Süre: 15 dakika
# Zorluk: Kolay – Orta

# Öğrenciden istenen: Bilgisayar 1–5 arasında gizli bir sayı belirlesin. 
# Oyuncu bu sayıyı tahmin etsin. Kontrol işlemi bir fonksiyon içerisinde yapılsın.


# Yanlış tahminde oyuncuya sayının daha büyük veya daha küçük olduğu söylensin

import random



def tahmin_kontrol(tahmin, gizli):
    if tahmin == gizli:
        return "Tebrikler Bildiniz!"
    elif tahmin < gizli:
        return "Daha büyük sayı dene!"
    else:
        return "Daha küçük sayı dene!"


gizli = random.randint(1,5)

tahmin = int(input("1-5 Arasında bir sayı tahmin edin: "))

sonuc = tahmin_kontrol(tahmin,gizli)

print(sonuc)