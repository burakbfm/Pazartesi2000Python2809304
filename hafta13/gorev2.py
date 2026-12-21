# # GÖREV 2 | Savunma Sistemi (15 dk)
# # Öğrenciden istenen: Saldırı ve savunma değerlerini kullanarak gerçek hasarı hesapla. Hasar negatif olmasın.
# # ⭐ Bonus: Oyuncunun kalan canını da hesapla.

# fonksiyon oluşturulcak. fonksiyonun adı hasar hesapla olacak 2 parametre alıcak saldırı ve savunma. savunmadan saldırı çıkıcak ve alınan hasar hesaplanıcak.
# bir can değişkeni belirleyin hasar canınmdan ne kadar götürdü onuda görelim

def hasar_hesapla(saldiri,savunma):
    hasar = saldiri - savunma
    return hasar

def can_azalt(can,hasar):
    return can - hasar


hasar = hasar_hesapla(30,12)
can = can_azalt(100,hasar)

print("Kalan Can: ", can)