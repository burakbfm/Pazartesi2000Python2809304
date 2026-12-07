# GÖREV 1 | Üç Deneme Hakkı

# Süre: 10 dakika
# Zorluk: Kolay

# Öğrenciden İstenenler
# - Gizli şifre 5 olsun.
# - Oyuncuya üç tahmin hakkı ver.
# - Doğru tahmin ederse döngü bitsin.
# - Yanlış tahmin ederse uyarı göster.

gizli = 5 # gizli şifremi değişkene kayıt ettim

for hak in range(1,4): # oyuncun 3 tahmin hakkı var for 3 tekrar yapıcak şekilde ayarlandı. hak sayılmak istenirse diye range(3) yeriner range(1,4) tercih edildi
    tahmin = int(input("Şifreyi gir: "))

    if tahmin == gizli:
        print("Kazandın!", hak,". Hakkında bildin")
        break # break komutu kaç tekrar olursa olsun eğer bu kod çalışırsa bütün döngü kapanır
    else:
        print("Yanlış Şifre!")