s=open('scratch/labels.py').read()
s=s.replace("'z3m6':(V2,R,980,1476,12,44)","'z3m6':(VP,Ctr,1024,1403,7,44)")
s=s.replace('''("The Shrine of\\nRu'Avitau",Ctr,1024,708,-42,44)''','''("The\\nShrine of\\nRu'Avitau",Ctr,1024,658,-42,44)''')
s=s.replace("708,40,46","708,45,44")
s=s.replace("labs=[]\n","""labs=[]
EX={'z3m8':('z3m6',(1097.2,1339),90.0,7,44),'z3m2':('z3m0',(947.8,1108.2),303.0,0,32),'z3m4':('z3m0',(1100.2,1108.2),237.0,0,32)}
WHY={'z3m0':'moved out above the ring: the name does not fit on or beside the dome; it names all seven ways into the shrine, whose arrows point at the dome',
'z3m6':'one name for both southern exits, 146 px apart (E-05)','z3mk':'above the outer island, clear of it and of the tower',
'z3me':'above the outer island, which stands right before the exit'}
""")
s=s.replace("    labs.append(l)\n","""    l['note']+='. '+(WHY.get(k) or ('arrow only: named by exit.zone_line:z3m0 (E-05)' if not t else 'placed at the arrow, between the grid lines'))
    labs.append(l)
for k,(o,a,ang,g,ln) in EX.items():
    l=copy.deepcopy(cur[o]); l['id']='exit.zone_line:'+k; l['anchor']['map']=list(a); l['arrow']={'angle':ang,'gap':g,'length':ln}
    l['label']={'text':'','align':'center','valign':'top','offset':[0,0]}; l['note']='brief: exit '+k+'. arrow only: named by exit.zone_line:'+o+' (E-05)'
    labs.append(l)
""")
open('scratch/labels.py','w').write(s)
