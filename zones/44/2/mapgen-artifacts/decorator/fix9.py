import re
p='scratch/build2.py';s=open(p).read()
s=re.sub(r"NW=\[.*\n","NW=['960,745','954,743','949,741','944,738','940,735']; NE=['1087,745','1093,743','1098,741','1103,738','1107,735']\n",s)
s=re.sub(r"WN=\[.*\n","WN=['648,1154','646,1148','644,1143','641,1139','638,1135']; WS=['647,1207','644,1212','642,1217','640,1222','638,1227']\n",s)
s=re.sub(r"add\('coast',f'<path id=\"coast\.west.*\nadd\('coast',f'<path id=\"coast\.north.*\n","""for i,c in enumerate(['building','water_edge','slope','stair']):
    for n,a,b in (('west-channel',WN,WS),('north-mouth',NW,NE)):
        k='' if i==0 else '.%d'%(i+1)
        add('coast',f'<path id="coast.{n}{k}" class="rm-s-{c}" data-layer="decorations" d="{line(a[i:i+2],b[i:i+2])}"/>')
""",s)
s=s.replace('3:(801,1044,.95,0)','3:(800,1047,.9,0)').replace('6:(838,1046,1,1)','6:(842,1050,.95,1)')
open(p,'w').write(s)
