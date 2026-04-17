# Fungsi untuk menghitung luas segitiga
def hitung_luas_segitiga(alas, tinggi):
    luas = (alas * tinggi) / 2
    return luas

# Fungsi untuk menampilkan hasil
def tampilkan_hasil(luas):
    print("Luas segitiga adalah:", luas)

# Program utama
alas = 10
tinggi = 5

hasil_luas = hitung_luas_segitiga(alas, tinggi)
tampilkan_hasil(hasil_luas)
