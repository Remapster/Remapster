s=open('scratch/w/lab.py').read()
i=s.index('N=['); j=s.index("d['labels']=[l for")
s=s[:i]+'''N=[b('shop.mp',447,"M & P's Market",(957,784),(1006,528,1170,524),'left',0,[[0,-256]]),
b('stables',443,"Chocobo Stables",(925,868),(1240,680,1418,631),'left',0,[[290,-188]]),
b('shop.viette',445,"Viette's Finest Weapons",(985,1018),(1290,917,1426,837),'left',240,[[45,-4],[280,-118]]),
b('shop.shields',444,"Durable Shields",(1085,1103),(1286,1063,1452,1063),'left',0,[]),
b('eatery',448,"Marble Bridge Eatery",(750,931),(562,910,403,890),'right',260,[]),
b('infirmary',446,"Infirmary Monberaux",(925,1232),(712,1301,588,1330),'right',200,[[-30,52]]),
b('temple',449,"Temple of the Goddess",(1022,1205),(690,1429,551,1468),'right',240,[[-67,206]])]
N[1]['note']+='; about 50 px lower, so that its leader crosses the street wall once and clears the balcony'
N[2]['note']+='; the grid line y=832 runs through that place, and from there the leader would cross two closed blocks: moved down, the leader leaves by the shop door and the east court'
N[5]['note']+='; the grid line y=1344 runs through that place: moved up'
N[6]['note']+='; the grid line y=1472 runs through that place: moved up'
N.append(dict(id='artisan-bridge',type='door',anchor=dict(map=[874,948]),label=dict(text='Artisan Bridge',offset=[0,0],align='center',valign='middle',rotate=60),note='gamemap: printed at (900, 1003); two piers stand there in the drawing, so it is moved up the street and set smaller to stay clear of them'))
'''+s[j:]
open('scratch/w/lab.py','w').write(s)
