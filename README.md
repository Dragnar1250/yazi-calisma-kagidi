# Yazı Çalışma Kâğıdı

1. sınıf için kılavuz çizgili (sarı bantlı) yazı çalışma kâğıdı hazırlayan Windows uygulaması.
MEB TemelYazi harfleriyle düz örnek, **silik (saydam)**, **kesik**, **noktalı** ve **içi boş** izleme satırları;
üstte okul / sınıf / öğrenci adı / tarih, altta öğretmen adı.

## İndir
[Son sürüm](https://github.com/Dragnar1250/yazi-calisma-kagidi/releases/latest) sayfasından:

- **YaziCalismaKagidi-Kurulum-x.y.z.exe** — kurulum (önerilen). Yönetici izni gerekmez; masaüstü ve Başlat menüsü kısayolu ekler, "Uygulamalar" listesinden kaldırılabilir.
- **YaziCalismaKagidi.exe** — kurulumsuz tek dosya.
- **TemelYazi-Kesik.ttf / TemelYazi-Noktali.ttf / TemelYazi-Kontur.ttf** — Word'de kullanmak için yazı tipleri.

Windows "bilgisayarınız korundu" derse: **Ek bilgi → Yine de çalıştır** (uygulama imzasız).

## Özellikler
- Hızlı doldurma: kelimeleri yaz, düzen seç (yarısı yazılı / tamamı / döngü / sadece izleme).
- Satır satır düzenleme, satır boyunca tekrarlama, 4 satır büyüklüğü, 5 bant rengi.
- Yazdır, PDF olarak kaydet, **şeffaf PNG** (arka planı saydam, 300 dpi).
- Kesik / noktalı / içi boş yazı tiplerini Word'e yükleme (Windows'un yazı tipi penceresiyle).
- Ayarlar hatırlanır; uygulama açılışta GitHub'daki yeni sürümü kontrol edip tek tıkla güncellenir.

## Yazı tipleri
Kesik, noktalı ve içi boş yazı tipleri, MEB TTKB'nin yayımladığı **TemelYazi** (HBY Tasarım) harflerinden türetilmiştir:
harflerin orta çizgisi çıkarılıp (`tools/skel.py`) kesik/noktalı olarak yeniden çizilir (`tools/build_fonts.py`).

## Derleme
- Sayfa: `python3 tools/build_page.py` (src/app.html + yazı tipleri → index.html)
- Exe: [Neutralinojs](https://neutralino.js.org) 6.5.0, `neu build --embed-resources`, ardından `tools/seticon.mjs` ile simge ve sürüm bilgisi.
- Kurulum: `makensis -DVERSION=x.y.z installer/kurulum.nsi`
