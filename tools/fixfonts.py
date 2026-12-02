"""Yazı tiplerini Windows yükleyicisinin beklediği sade biçime getirir."""
import sys
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._n_a_m_e import NameRecord
for path, fam, ps in [('TemelYazi-Kesik.ttf','TemelYazi Kesik','TemelYaziKesik'),
                      ('TemelYazi-Noktali.ttf','TemelYazi Noktalı','TemelYaziNoktali'),
                      ('TemelYazi-Kontur.ttf','TemelYazi Kontur','TemelYaziKontur')]:
    f = TTFont(path)
    if 'ltag' in f: del f['ltag']
    asc = fam.replace('ı','i')
    recs = {0: 'Derived from TemelYazi (MEB TTKB, HBY Tasarim)', 1: fam, 2: 'Regular', 3: ps + '-Regular;1.003',
            4: fam, 5: 'Version 1.003', 6: ps + '-Regular', 8: 'Yazi Calisma Kagidi', 9: 'HBY Tasarim (TemelYazi); turev',
            10: 'TemelYazi harflerinin orta cizgisinden uretilmis yazi calismasi yazi tipi.'}
    name = newTable('name'); name.names = []
    for nid, s in recs.items():
        name.setName(s, nid, 3, 1, 0x409)                         # Windows, Unicode BMP, en-US
        name.setName(s.replace('ı','i') if nid in (1, 4) else s, nid, 1, 0, 0)   # Mac Roman, yalnız ASCII
    f['name'] = name
    o = f['OS/2']
    o.version = 4
    o.ulCodePageRange1 = (1 << 0) | (1 << 1) | (1 << 4)   # Latin 1, Latin 2, Türkçe
    o.ulCodePageRange2 = 0
    o.usDefaultChar = 0; o.usBreakChar = 32; o.usMaxContext = 1
    o.fsSelection = 0x40   # REGULAR
    o.fsType = 0
    f['head'].fontRevision = 1.003
    f['post'].isFixedPitch = 0
    f.save(path)
    g = TTFont(path)
    print(path, 'tablolar', sorted(k for k in g.keys() if k != 'GlyphOrder'), 'kod sayfası', hex(g['OS/2'].ulCodePageRange1),
          'adlar', sorted({(n.platformID, n.nameID) for n in g['name'].names})[:4], '...')
