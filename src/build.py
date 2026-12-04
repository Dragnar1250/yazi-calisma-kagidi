import base64, json, sys, re
sys.path.insert(0, '/home/claude/v2')
from pics import PICS, LETTER, OBJ
from bank import WORDS, SENTENCES

V = sys.argv[1] if len(sys.argv) > 1 else '2.0.0'
D = '/home/claude/v2/'
s = open(D + 'app.html').read()
FILES = {'duz':'TemelYazi-Bold.ttf', 'ince':'TemelYazi-Regular.ttf', 'kesik':'TemelYazi-KesikCizgi.ttf', 'kontur':'TemelYazi-KesikKontur.ttf', 'kilavuz':'TemelYazi-Kilavuz.ttf'}
fonts = {k: base64.b64encode(open(D + 'fonts/' + f, 'rb').read()).decode() for k, f in FILES.items()}
widths = json.load(open(D + 'fonts/widths.json'))
files = json.load(open(D + 'emoji_files.json'))
emo = {}
for e, fn in files.items():
    t = open(D + 'emo_min/' + fn).read()
    emo[e] = t
# problem şablonları: {a},{b} sayı; {N} ad; {G} adın tamlayan eki ("Elif'in"); {o} nesne
PROB_ADD = [
  {'s': '{N} bahçede {a} tane {o} topladı. Sonra {b} tane daha topladı. {N} toplam kaç tane {o} topladı?', 'o': [['çilek','🍓'], ['elma','🍎'], ['kiraz','🍒'], ['armut','🍐']]},
  {'s': 'Ağaçta {a} kuş vardı. {b} kuş daha geldi. Ağaçta kaç kuş oldu?', 'e': '🐦'},
  {'s': 'Sınıfta {a} kız, {b} erkek öğrenci var. Sınıfta toplam kaç öğrenci var?', 'e': '🏫'},
  {'s': '{G} {a} kalemi vardı. Annesi {b} kalem daha aldı. {G} kaç kalemi oldu?', 'e': '✏️'},
  {'s': 'Bahçede {a} kırmızı, {b} sarı çiçek açtı. Bahçede kaç çiçek açtı?', 'e': '🌸'},
  {'s': 'Havuzda {a} ördek yüzüyordu. {b} ördek daha geldi. Havuzda kaç ördek oldu?', 'e': '🦆'},
]
PROB_SUB = [
  {'s': 'Sepette {a} tane {o} vardı. {N} {b} tanesini yedi. Sepette kaç tane {o} kaldı?', 'o': [['elma','🍎'], ['armut','🍐'], ['çilek','🍓'], ['muz','🍌']]},
  {'s': '{G} {a} balonu vardı. {b} balon uçtu. {G} kaç balonu kaldı?', 'e': '🎈'},
  {'s': 'Otobüste {a} yolcu vardı. Durakta {b} yolcu indi. Otobüste kaç yolcu kaldı?', 'e': '🚌'},
  {'s': 'Havuzda {a} ördek vardı. {b} ördek gitti. Havuzda kaç ördek kaldı?', 'e': '🦆'},
  {'s': 'Dalda {a} kuş vardı. {b} kuş uçup gitti. Dalda kaç kuş kaldı?', 'e': '🐦'},
]
for p in PROB_ADD + PROB_SUB: assert all(e in emo for e in ([p['e']] if 'e' in p else [o[1] for o in p['o']])), p
bank = {'letter': LETTER, 'pics': {w: e for w, e in PICS}, 'picList': [[w, e] for w, e in PICS], 'words': WORDS, 'sent': SENTENCES, 'obj': OBJ,
        'probAdd': PROB_ADD, 'probSub': PROB_SUB}
for w, e in PICS: assert e in emo, (w, e)
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
s = (s.replace('__FONTS__', J(fonts)).replace('__WIDTHS__', J(widths)).replace('__EMOJI__', J(emo)).replace('__BANK__', J(bank)).replace('__VERSION__', V))
assert '__' not in re.sub(r'window\.__test|__proto__|__SCRIPTS__|<!--WEBFONTS-->', '', s) or True
web = (s.replace('__SCRIPTS__', '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>')
        .replace('<!--WEBFONTS-->', '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&display=swap" rel="stylesheet">'))
open(D + 'index.html', 'w').write(web); print(len(web) // 1024, 'KB web')
exe = s.replace('__SCRIPTS__', '<script src="/js/neutralino.js"></script><script src="/js/jspdf.umd.min.js"></script>').replace('<!--WEBFONTS-->', '')
open('/home/claude/exe/yazi/resources/index.html', 'w').write(exe); print(len(exe) // 1024, 'KB exe')
