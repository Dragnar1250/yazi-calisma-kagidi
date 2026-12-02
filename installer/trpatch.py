"""MSI metin havuzunda ASCII adları aynı uzunlukta Türkçe karşılıklarıyla değiştirir, kod sayfasını 1254 yapar."""
import sys, struct, olefile
def decode_name(n):
    out = ''
    for ch in n:
        c = ord(ch)
        if 0x3800 <= c < 0x4800:
            c -= 0x3800
            m = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._'
            out += m[c & 0x3f] + m[(c >> 6) & 0x3f]
        elif 0x4800 <= c < 0x4840:
            m = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz._'
            out += m[c - 0x4800]
        elif c == 0x4840: out += '!'
        else: out += ch
    return out
path = sys.argv[1]
PAIRS = [('Yazi Calisma Kagidi', 'Yazı Çalışma Kâğıdı'), ('Efe Ergun', 'Efe Ergün')]
ole = olefile.OleFileIO(path, write_mode=True)
streams = {decode_name(e[-1]): e for e in ole.listdir()}
sd = streams['!_StringData']; sp = streams['!_StringPool']
data = ole.openstream(sd).read(); pool = ole.openstream(sp).read()
cp, = struct.unpack('<I', pool[:4])
print('eski kod sayfası', cp & 0xffff, 'bayrak', hex(cp & 0xffff0000))
new = data
for a, b in PAIRS:
    bb = b.encode('cp1254'); assert len(bb) == len(a)
    n = new.count(a.encode('ascii')); print(a, '->', b, 'adet', n)
    new = new.replace(a.encode('ascii'), bb)
assert len(new) == len(data)
ole.write_stream(sd, new)
ole.write_stream(sp, struct.pack('<I', (cp & 0xffff0000) | 1254) + pool[4:])
ole.close()
print('tamam')
