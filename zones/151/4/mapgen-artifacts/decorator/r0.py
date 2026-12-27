import re,json
p='out/decor.svg';s=open(p).read()
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S)
def drop(i):
    global s
    s,n=re.subn(r'<[^>]*\bid="%s"[^>]*/>\n'%re.escape(i),'',s);assert n==1,i
for i in ['drop-line','drop-arrow','trap-floor','trap-floor-arrow','trap-shrine']+['nest-%d'%k for k in range(1,7)]:drop(i)
def add(g,x):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+x+'\n',s);assert n==1
add('north-corridor','<use id="one-way-north" data-layer="decorations" href="#rm-one-way" x="948" y="567" width="112" height="40" transform="rotate(-90 992 588)"/>')
add('trap-room','<circle id="trap-room-statue" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="992" cy="857" r="3"/>')
s=s.replace('815.5','814')
open(p,'w').write(s)
json.dump({"units":"px","labels":[]},open('out/labels.json','w'),indent=2)
