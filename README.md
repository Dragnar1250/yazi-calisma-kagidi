# Yazı Çalışma Kâğıdı

1\. sınıf öğretmenleri için çalışma kâğıdı hazırlayan Windows uygulaması: **MEB 2024 (Türkiye Yüzyılı Maarif Modeli)**
resmî TemelYazi yazı tipleri ve kılavuz çizgileriyle. Kâğıdı seç, ayarla, yazdır ya da PDF olarak kaydet.

## İndir
- **[Kurulum (.msi)](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/YaziCalismaKagidi-Kurulum-2.1.0.msi)** — yönetici izni gerekmez; masaüstü ve Başlat menüsü kısayolu ekler.
- **[Kurulumsuz (taşınabilir) zip](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/YaziCalismaKagidi-Tasinabilir-2.1.0.zip)** — klasöre çıkar, `YaziCalismaKagidi.exe`'yi çalıştır.

**Kendi kendine güncellenir:** uygulama açılınca yeni sürümü denetler, uygulama dosyasını (`resources.neu`) indirip
SHA-256 ile doğrular ve yerine yazar; kurulum indirmek gerekmez (`dist/guncelleme.json`).

## Kâğıtlar
**İlk okuma yazma:** Harf yazma (oklu örnek, resim, azalan kesik izler) · Hece ve kelime yazma · Cümle yazma ·
Görsel dikte (ipuçlu) · Eksik harfi tamamla · Serbest yazı çalışması (satır satır ayar, tekrar ve kademe).
Kelime ve cümleler, MEB 2024 harf gruplarına göre "öğrenilen son harf"e kadar süzülür:
a n e t i l · o k u r ı m · ü s ö y d z · ç b g c ş · p h v ğ f j.

**Matematik:** Rakam ve sayı yazma · Say ve yaz (nesne / onluk çerçeve) · Sayı kadar boya · Onluk ve birlik ·
Sıra sayısı · Ritmik sayma (1'er, 2'şer, 5'er, 10'ar; ileri/geri) · Örüntü · Toplama ve çıkarma (yan yana / alt alta,
sıfırın etkisi, eşit sayıların farkı, toplamı 10) · Verilmeyeni bulma · Eşitlik ve terazi · Büyük/küçük/eşit · Problemler.
İsteğe bağlı cevap anahtarı sayfası, "Yeni örnek" ile yeni sorular.

Ortak: okul / sınıf / öğrenci adı / tarih / öğretmen, MEB 2024 üç çizgili kılavuz ya da dört çizgi, bant rengi,
renkli ya da siyah-beyaz baskı, çok sayfa, yazdır · PDF · PNG.

## Kaynaklar ve lisanslar
- Yazı tipleri: MEB Talim ve Terbiye Kurulu Başkanlığı'nın 12.06.2024'te ders kitapları ve eğitim araçlarında kullanılmak
  üzere yayımladığı **Temel Yazı** ailesi (tasarım: Hasan Basri Yılmaz). Uygulama PDF için bunların TrueType alt kümelerini taşır
  (`src/conv.py`); harf biçimleri değiştirilmez. Özgün OTF dosyaları kurulumla `YaziTipleri` klasörüne gelir.
- Resimler: [Microsoft Fluent Emoji](https://github.com/microsoft/fluentui-emoji) (MIT).
- Uygulama kabuğu: [Neutralinojs](https://github.com/neutralinojs/neutralinojs) 6.5.0'ın **değiştirilmemiş resmî exe'si** (MIT).

## Derleme
- Sayfa: `python3 src/build.py <sürüm>` (src/app.html + yazı tipleri + resimler → index.html / resources)
- Paket: Neutralino `neu build` → `resources.neu`; kurulum: `wixl -D Version=x.y.z installer/kurulum.wxs` + `installer/trpatch.py`.
