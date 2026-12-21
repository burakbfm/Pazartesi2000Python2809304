# GÖREV 3 | Düşmana Saldır (10 dk)

# Öğrenciden istenen: Düşmanın canından oyuncunun saldırı değerini çıkaran bir fonksiyon yaz.

# ⭐ Bonus: Düşman yenildiyse mesaj göster.

# 1. GÖSTERİM HATALI OLAN
def saldir(can,hasar):
    return can -hasar

dusman_can = saldir(20,30)

print("1. GÖSTERİM Düşman Canı:", dusman_can) # -10

# 2. GÖSTERİM

def saldir2(can,hasar):
    return max(can-hasar,0) # max fonksiyonu içerisinde hangisi büyükse onu döndürür.
# bu yüzden içeride 0 değeri tutarsak can-hasar negatife düşse bile max içindeki en büyük değer 0 olacağı için 0 döndürürür

dusman_can2 = saldir2(200,30)

print("2. GÖSTERİM Düşman Canı:", dusman_can2) # -10

# 3. GÖSTERİM
def saldir3(can,hasar):
    if hasar > can:
        return 0
    return can - hasar

dusman_can3 = saldir3(20,30)

print("3. GÖSTERİM Düşman Canı:", dusman_can3) # -10

if dusman_can3 == 0:
    print("Düşman yenildi.")