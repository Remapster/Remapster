import json
p='out/labels.json';j=json.load(open(p))
new={'z760':(992,1394,None,84,"gamemap: printed at (991, 1395); 1 px up, to keep clear of the grid line"),
'z764':(1183,676,None,84,"gamemap: printed at (1183, 687). Moved up 11 px, clear of the grid line y 704; one line, as the halls that lay there are gone (remark only-the-game-maps-halls)"),
'z762':(256,601,None,84,"gamemap: printed at (280, 587). Moved down and left, clear of the grid line y 576 and of the closed gate at 440,620"),
'z766':(1318,545,None,84,"gamemap: printed at (1318, 555). Moved up 10 px, clear of the grid line y 576; one line, as the halls that lay there are gone (remark only-the-game-maps-halls)"),
'z768':(1892,1280,170,52,"gamemap: printed at (1870, 1344), wrapped as there. Moved up between the grid lines y 1216 and 1344, to the head of its arrow")}
for l in j['labels']:
    x,y,w,a,n=new[l['id'].split(':')[1]]
    ax,ay=l['anchor']['map']; l['label']['offset']=[x-ax,y-ay]; l['label'].pop('wrap',0)
    if w: l['label']['wrap']=w
    else: l['label']['wrap']=320
    l['arrow']['length']=a; l['note']=n
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
