import base64, json
s = open('/home/claude/app/app.html').read()
o = '/home/claude/work/out/'
for k, f in (('__DUZ__','TemelYazi-Duz.ttf'),('__KESIK__','TemelYazi-Kesik.ttf'),('__NOKTA__','TemelYazi-Noktali.ttf'),('__KONTUR__','TemelYazi-Kontur.ttf')):
    s = s.replace(k, base64.b64encode(open(o+f,'rb').read()).decode())
s = s.replace('__WIDTHS__', json.dumps(json.load(open(o+'widths.json')), ensure_ascii=False))
web = s.replace('__SCRIPTS__', '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>')
open('/home/claude/app/index.html','w').write(web); print(len(web)//1024, 'KB web')
exe = s.replace('__SCRIPTS__', '<script src="/js/neutralino.js"></script><script src="/js/jspdf.umd.min.js"></script>').replace('<link rel="preconnect" href="https://fonts.googleapis.com">','').replace('<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;700&display=swap" rel="stylesheet">','')
open('/home/claude/exe/yazi/resources/index.html','w').write(exe); print(len(exe)//1024, 'KB exe')
