import json
d=json.load(open('labels.json')) if json.load(open('labels.json'))['labels'] else json.load(open('out/labels.json'))
L={l['id'].split(':')[-1]:l for l in d['labels']}
def ex(k,anchor=None,ang=None,gap=8,length=84,off=(0,0),align='center',valign='middle',why=''):
    l=L[k]
    if anchor: l['anchor']['map']=list(anchor)
    if ang is not None: l['arrow']['angle']=ang
    l['arrow'].update(gap=gap,length=length)
    ax,ay=l['anchor']['map']
    l['label'].update(offset=[round(off[0]-ax,1),round(off[1]-ay,1)],align=align,valign=valign)
    l['note']=l['note'].split('; ')[0]+'; '+why
ex('z790',gap=44,length=84,off=(808,512),why='gamemap: one name printed at (1040, 450) for the three ways; they lie over 160 px apart, so each has its own (E-05)')
ex('z792',gap=44,length=110,off=(1044,396),why='gamemap: printed at (1040, 450)')
ex('z794',gap=43,length=84,off=(1334,512),why='gamemap: one name printed at (1040, 450) for the three ways (E-05)')
ex('z79a',gap=88,length=84,off=(1668,796),why='gamemap: printed at (1664, 804), above its arrow')
ex('z798',anchor=(948,1472),gap=8,length=50,off=(948,1568),why='not named on the game map; anchor moved to the end of the drawn way')
ex('z796',anchor=(595,1250),ang=180.0,gap=12,length=84,off=(390,1250),why='not named on the game map; anchor moved to the end of the drawn way, arrow west as a wood lies north')
w=json.load(open('water-names.json'))['labels'][0]
w['type']='sea'; w['label'].update(text='Senroh\nSea',offset=[16,36]); w['note']='gamemap: printed at (1602, 1116); anchor from water-names.json, type sea and a line per word (N-14), moved 36 px down, as the grid line y 1088 would run through a word, and 16 px right, clear of the coast'
d['labels']=[l for l in d['labels'] if l['id']!=w['id']]+[w]
json.dump(d,open('out/labels.json','w'),indent=1)
