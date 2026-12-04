# Kelime, hece ve cümle bankası. Hangi gruba düştüğü harflerden otomatik hesaplanır (MEB 2024 sırası).
WORDS = """
at al an el en et ana anne ata ela ile ilan lale nane tane tel ten tat net alet atlet anla atla tatil elle anten ilet eli eti
okul kalem elma ekmek inek kol kum mum kutu kuru mor kara kar kek ok oku okur koku kilim kilit kule kale tren roket motor
limon armut mantar tilki kurt kartal tırtıl arı terlik ırmak ılık kırk nar tok erik ekim kemer tamam nine torun kulak tarak
kart otel kilo ulu mutlu tuluk ruloo
süt üzüm ay ayı yıldız deniz domates dondurma yumurta kuzu saat söz yüz dede ödev öykü sarı dere sis ses yol yemek sıra masa
kedi ördek aslan maymun zil tuz muz makas kaktüs ayak yunus mısır ananas kamyon sandık yastık düdük türkü sözlük soru sayı
yazı oyun diz dil dost yuva ayna kuyruk sarımsak tuzluk durak
çilek balık balon gemi güneş çiçek gül kuş böcek şeker şemsiye ateş taç diş keçi karınca kelebek bulut bebek bisiklet çanta
gece cam ceylan şarkı güzel çay bal robot otobüs uçak kaşık şişe cümle bilgi gök göz gözlük sabun bulmaca çocuk okuma
top kitap köpek kirpi fil fare havuç ev anahtar ağaç dağ yaprak pasta patates peynir karpuz portakal şeftali ahtapot tavşan
kaplumbağa civciv zürafa vişne jeton ıspanak paten gökkuşağı tavuk horoz penguen panda ampul hediye yağmur park vapur fener
defter çorap jöle plaj hafta
""".split()
WORDS = [w for w in WORDS if w != 'ruloo']

SENTENCES = """
Ela at al.
Ali, nane al.
Lale ile Nil.
Anne, Ela ile Ali.
Ela, tel al.
Kemal elma al.
Mert kalem al.
Anne ekmek al.
Melek limon al.
Ömer armut al.
Kerem okula koştu.
Tilki ile kartal.
Arı uçtu.
Okul tatil oldu.
Deniz süt istedi.
Dedem saat aldı.
Kuzu otları yedi.
Selim ödev yazdı.
Ördek suda yüzdü.
Sude üzüm yedi.
Kedi süt istedi.
Annem domates aldı.
Duru erik yedi.
Babam balık tuttu.
Ceren çiçek suladı.
Kuşlar uçtu.
Güneş battı.
Bebek uyudu.
Çocuklar bisiklet sürdü.
Gece yıldızlar çıktı.
Bugün okulda şarkı söyledik.
Ceylan çok hızlı koştu.
Pazar günü parka gittik.
Tavşan havuç yedi.
Ağaçta kuşlar ötüyor.
Fatma vapura bindi.
Hava çok güzel.
Köpek top ile oynadı.
Defterimi çantama koydum.
Hediye paketini açtım.
Yağmur yağınca şemsiye açtık.
Jale jöle yedi.
Fil hortumu ile su içti.
Ela ile Ali okula gitti.
Annem pasta yaptı.
Kitap okumayı severim.
Elif kırmızı balon aldı.
Kardeşim kediyi sever.
Dedemle parkta yürüdük.
Tilki kuyruk salladı.
Kemal tren ile ilk kez okula?
""".strip().split('\n')
SENTENCES = [s for s in SENTENCES if not s.endswith('?')]
