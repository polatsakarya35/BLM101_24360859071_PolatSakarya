# -------------------------------------------------------------------------
# Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği Bölümü
# BLM101 - Bilgisayar Mühendisliğine Giriş Dersi Dönem Projesi
# Konu: RLE (Run-Length Encoding) Sıkıştırıcı
# Hazırlayan: Polat Sakarya
# -------------------------------------------------------------------------

def rle_encode(veri):
    """Ardışık karakterleri sayarak sıkıştırma işlemini gerçekleştirir."""
    if not veri:
        return ""
    
    sıkıstırılmıs = ""
    onceki_karakter = veri[0]
    sayac = 0
    
    for karakter in veri:
        if karakter == onceki_karakter:
            sayac += 1
        else:
            sıkıstırılmıs += str(sayac) + onceki_karakter
            onceki_karakter = karakter
            sayac = 1
    
    # Son karakter grubunu ekle
    sıkıstırılmıs += str(sayac) + onceki_karakter
    return sıkıstırılmıs

def rle_decode(veri):
    """Sıkıştırılmış RLE formatını tekrar eski haline döndürür."""
    cozulmus = ""
    sayi_kısmı = ""
    
    for karakter in veri:
        if karakter.isdigit():
            sayi_kısmı += karakter
        else:
            # Okunan sayı kadar karakteri yan yana yaz
            cozulmus += karakter * int(sayi_kısmı)
            sayi_kısmı = ""
    return cozulmus

def main():
    print("--- RLE Sıkıştırma Algoritması Uygulaması ---")
    girdi = input("Sıkıştırılacak metni girin (Örn: AAAAABBBCCDAA): ")
    
    if girdi:
        # Sıkıştırma (Encoding)
        sıkısan = rle_encode(girdi)
        # Geri Çözme (Decoding)
        cozulen = rle_decode(sıkısan)
        
        # Sıkıştırma Oranı Hesaplama
        # Formül: ((Orijinal Boyut - Sıkışmış Boyut) / Orijinal Boyut) * 100
        oran = ((len(girdi) - len(sıkısan)) / len(girdi)) * 100
        
        print(f"\nOrijinal Veri: {girdi} (Uzunluk: {len(girdi)})")
        print(f"Sıkışmış Veri: {sıkısan} (Uzunluk: {len(sıkısan)})")
        print(f"Geri Çözülen:  {cozulen}")
        print(f"Sıkıştırma Oranı: %{oran:.2f}")
    else:
        print("Lütfen bir metin giriniz.")

if __name__ == "__main__":
    main()