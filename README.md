# Yazı Çalışma Kâğıdı

1\. sınıf için kılavuz çizgili (sarı bantlı) yazı çalışma kâğıdı hazırlayan Windows uygulaması.
MEB TemelYazi harfleriyle düz örnek, **silik (saydam)**, **kesik**, **noktalı** ve **içi boş** izleme satırları;
üstte okul / sınıf / öğrenci adı / tarih, altta öğretmen adı.

## İndir
[Releases](https://github.com/Dragnar1250/yazi-calisma-kagidi/releases/latest) sayfasından ya da doğrudan:

- **[Kurulum (önerilen, .msi)](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/YaziCalismaKagidi-Kurulum-1.2.4.msi)** — yönetici izni gerekmez; masaüstü ve Başlat menüsü kısayolu ekler, "Uygulamalar" listesinden kaldırılabilir.
- **[Kurulumsuz (taşınabilir) zip](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/YaziCalismaKagidi-Tasinabilir-1.2.4.zip)** — klasöre çıkar, `YaziCalismaKagidi.exe`'yi çalıştır.
- Word için yazı tipleri: [Kesik](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/TemelYazi-Kesik.ttf) · [Noktalı](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/TemelYazi-Noktali.ttf) · [İçi boş](https://github.com/Dragnar1250/yazi-calisma-kagidi/raw/main/dist/TemelYazi-Kontur.ttf)

Yeni sürüm çıkınca uygulama haber verir; "Yeni sürümü indir" ile kurulum iner (`dist/surum.json`).

Not: Uygulama, [Neutralinojs](https://github.com/neutralinojs/neutralinojs) 6.5.0'ın **değiştirilmemiş resmi exe'sini** kullanır; uygulamanın kendisi yanındaki `resources.neu` dosyasındadır.

Windows "bilgisayarınız korundu" derse: **Ek bilgi → Yine de çalıştır** (uygulama imzasız).

## Özellikler
- Hızlı doldurma: kelimeleri yaz, düzen seç (yarısı yazılı / tamamı / döngü / sadece izleme).
- Satır satır düzenleme, satır boyunca tekrarlama, 4 satır büyüklüğü, 5 bant rengi.
- Yazdır, PDF olarak kaydet, **şeffaf PNG** (arka planı saydam, 300 dpi).
- Satırda kaç kez yazılacağı (gerisi öğrenciye boş kalır) ve tekrarlarda kademeli geçiş (Düz → Silik → Kesik → Noktalı ya da giderek solma).
- Kesik / noktalı / içi boş yazı tiplerini Word'e yükleme (Windows'un yazı tipi penceresiyle).
- Ayarlar hatırlanır; yeni sürüm çıkınca uygulama haber verir.

## Yazı tipleri
Kesik, noktalı ve içi boş yazı tipleri, MEB TTKB'nin yayımladığı **TemelYazi** (HBY Tasarım) harflerinden türetilmiştir:
harflerin orta çizgisi çıkarılıp (`tools/skel.py`) kesik/noktalı olarak yeniden çizilir (`tools/build_fonts.py`).

## Derleme
- Sayfa: `python3 tools/build_page.py` (src/app.html + yazı tipleri → index.html)
- Uygulama paketi: [Neutralinojs](https://neutralino.js.org) 6.5.0, `neu build` → `resources.neu`; exe resmi Neutralino exe'sidir (değiştirilmez).
- Kurulum (MSI, kullanıcıya özel): `wixl -D Version=x.y.z installer/kurulum.wxs` ardından `installer/trpatch.py` (Türkçe adlar).
