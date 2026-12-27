import json
d=json.load(open('labels.json')) if 0 else json.load(open('out/labels.json'))
L={l['id'][-4:]:l for l in d['labels']}
def put(k,angle,start,ln,cx,cy,printed,why,al='center',text="Ru'Aun Gardens"):
    # anchor on the exit's axis; arrow start = anchor + gap along angle
    l=L[k]; l['arrow']={'angle':angle,'gap':start[2],'length':ln}
    l['anchor']={'map':[start[0],start[1]]}
    l['label']={'text':text,'align':al,'valign':'middle','offset':[round(cx-start[0]),round(cy-start[1])]}
    l['note']=f'gamemap: printed at ({printed[0]}, {printed[1]}); exits.json {k}. '+why
def both(a,b,angle,start,ln,cx,cy,pr,pr2,why,**k):
    put(a,angle,start,ln,cx,cy,pr,why,**k)
    m={0:180,90:90,270:270}[angle]
    put(b,m,(2048-start[0],start[1],start[2]),ln,2048-cx,cy,pr2,why,**k)
both('z4xe','z4x8',0,(518,416,48),62,388,376,(342,384),(1706,384),'One line, close to where it is printed; the arrow is in line with the stairs and starts past the passage beside them.')
both('z4xc','z4xa',90,(800,454,60),76,800,668,(787,706),(1295,706),'One line, centred under its arrow, between two grid lines.')
both('z4xg','z4x6',0,(390,1056,94),70,718,983,(686,1024),(1356,1024),'One line, just under the grid line, well clear of the lone round room below it (F002).')
both('z4xi','z4x4',0,(454,1476,44),84,758,1498,(750,1476),(1298,1476),'Serves the arrow of the south exit beside it too, as on the game map. The arrow is raised off the hall below.')
both('z4x0','z4x2',270,(864,1722,76),84,864,1502,(750,1476),(1298,1476),'The game map prints one name for this exit and the southwest or southeast one: that label stands for both.',text='')
json.dump(d,open('out/labels.json','w'),indent=1)
