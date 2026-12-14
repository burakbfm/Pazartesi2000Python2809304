# GÖREV 3 | Karakter Hayatta mı?

# Süre: 10 dakika
# Zorluk: Kolay

# Öğrenciden İstenenler

# - can_durumu isminde fonksiyon oluştur.
# - Can 0 ise "Oyun bitti!"
# - Can 30 veya altındaysa "Kritik can!"
# - Diğer durumlarda "Savaş devam ediyor!"

# ⭐ Bonus – Tam Can Kontrolü
# İstenen: Can tam olarak 100 ise "Tam can!" mesajı göster.

def can_durumu(can):
    if can <= 0:
        return "Oyun Bitti!"
    elif can <= 30:
        return "Kritik Can!"
    elif can == 100:
        return "Tam Can!"
    else:
        return "Savaş Devam Ediyor!"


print(can_durumu(100))
print(can_durumu(70))
print(can_durumu(20))
print(can_durumu(0))