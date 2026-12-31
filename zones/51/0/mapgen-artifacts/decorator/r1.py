import re,json
s=open('decor.svg').read()
s=re.sub(r'<use href="#rm-(bush-\d|mountain)"[^>]*/>\n','',s)
def mt(x,y,k,m=0):
    w,h=120*k,80*k
    return f'<use href="#rm-mountain" data-layer="landmarks" x="{x}" y="{y}" width="{w:.1f}" height="{h:.1f}"'+(f' transform="translate({2*x+w:.1f} 0) scale(-1 1)"' if m else '')+'/>'
i=s.index('<g id="zfech-rise"'); j=s.index('\n',i)+1
s=s[:j]+'\n'.join([mt(886,892,1),mt(732,930,.93,1),mt(958,902,1.07,1)])+'\n'+s[j:]
open('out/decor.svg','w').write(s)
d=json.load(open('labels.json'))
for l in d['labels']:
    if l['id']=='relief.zfech-rise':
        l['label']['offset']=[26,33]; l['note']='gamemap: printed at (930, 965); moved down, clear of the mountains and the grid line y 960'
json.dump(d,open('out/labels.json','w'),indent=2,ensure_ascii=False)
