# RLE (Run-Length Encoding) Sıkıştırıcı

## 📋 Proje Bilgileri

**Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş  
**Üniversite:** Bursa Teknik Üniversitesi  
**Bölüm:** Bilgisayar Mühendisliği  
**Konu:** RLE (Run-Length Encoding) Sıkıştırma Algoritması  
**Hazırlayan:** Polat Sakarya  
**Öğrenci Numarası:** 24360859071
**Proje Tarihi:** 11 Ocak 2026

---

## 🎥 Proje Videosu

Projenin detaylı açıklaması ve çalışma videosu için aşağıdaki YouTube linkini ziyaret edebilirsiniz:

🔗 [Proje Sunum Videosu](https://www.youtube.com/watch?v=Fj_xzwdvHcQ&t=56s)

---

## 📖 Proje Açıklaması

Bu proje, **RLE (Run-Length Encoding)** algoritmasının Python programlama dili kullanılarak uygulanmasını içermektedir. 

### Ne Yapar?
RLE, ardışık tekrar eden karakterleri sayı ve karakter çifti olarak kodlayarak veri sıkıştırma işlemi gerçekleştiren basit ve etkili bir sıkıştırma yöntemidir. Program, kullanıcıdan metin alır, sıkıştırır, geri çözer ve sıkıştırma oranını hesaplar.

**Örnek:**
- Orijinal Veri: `AAAAABBBCCDAA` (13 karakter)
- Sıkıştırılmış Veri: `5A3B2C1D2A` (10 karakter)
- Sıkıştırma Oranı: %23.08

---

## 🔧 Kurulum ve Kullanım

### Kurulum
Bu proje herhangi bir ek kütüphane gerektirmez. Sadece **Python 3.x** yüklü olması yeterlidir.

### Çalıştırma
```bash
cd Kodlar
python main.py
```

Program çalıştırıldığında, sıkıştırılacak metni girmeniz istenir. Örnek giriş: `AAAAABBBCCDAA`

---

## 💻 Kod Açıklaması

### `rle_encode(veri)`
Sıkıştırma (encoding) işlemini gerçekleştirir. Ardışık tekrar eden karakterleri sayar ve sayı-karakter formatında kodlar.

**Örnek:** `"AAAAABBB"` → `"5A3B"`

### `rle_decode(veri)`
Sıkıştırılmış veriyi eski haline döndürür (decoding). Sayı-karakter çiftlerini okuyarak orijinal veriyi yeniden oluşturur.

**Örnek:** `"5A3B"` → `"AAAAABBB"`

### `main()`
Ana program fonksiyonu. Kullanıcıdan girdi alır, sıkıştırma/çözme işlemlerini gerçekleştirir ve sonuçları (orijinal veri, sıkıştırılmış veri, geri çözülen veri, sıkıştırma oranı) gösterir.

---

## 🧮 Algoritma Mantığı (Detaylı Açıklama)

### Sıkıştırma (Encoding) Mantığı
1. Veriyi karakter karakter okur
2. Ardışık aynı karakterleri sayar
3. Her karakter grubu için: sayı + karakter formatında kodlar
4. Örnek: `"AAA"` → `"3A"` (3 tane A karakteri)

**Çalışma Prensibi:**
- İlk karakteri alır ve sayacı 1 yapar
- Sonraki karakterler aynıysa sayacı artırır
- Farklı karakter geldiğinde, önceki grubu (sayı + karakter) kodlar ve yeni karakteri başlatır
- Son karakter grubunu da kodlar

### Geri Çözme (Decoding) Mantığı
1. Sıkıştırılmış veriyi karakter karakter okur
2. Rakamları biriktirir, harf geldiğinde sayı kadar o karakteri çıktıya ekler
3. Örnek: `"3A"` → `"AAA"` (3 kere A karakteri)

**Çalışma Prensibi:**
- Her karakteri kontrol eder
- Rakamsa, sayı kısmına ekler
- Harf geldiğinde, biriktirilen sayı kadar o karakteri çözülmüş veriye ekler
- Sayı kısmını sıfırlar ve devam eder

### Sıkıştırma Oranı Hesaplama
Sıkıştırma oranı, verinin ne kadar küçüldüğünü gösterir:
```
Sıkıştırma Oranı = ((Orijinal Boyut - Sıkışmış Boyut) / Orijinal Boyut) × 100
```

**Not:** RLE algoritması, ardışık tekrar eden karakterlerin fazla olduğu verilerde daha etkilidir.

---

## 📊 Örnek Çıktı

```
--- RLE Sıkıştırma Algoritması Uygulaması ---
Sıkıştırılacak metni girin (Örn: AAAAABBBCCDAA): AAAAABBBCCDAA

Orijinal Veri: AAAAABBBCCDAA (Uzunluk: 13)
Sıkışmış Veri: 5A3B2C1D2A (Uzunluk: 10)
Geri Çözülen:  AAAAABBBCCDAA
Sıkıştırma Oranı: %23.08
```

---

## 👨‍💻 Geliştirici

**Polat Sakarya**  
Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği Bölümü
