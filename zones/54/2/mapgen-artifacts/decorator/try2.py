import subprocess,re
from PIL import Image
src=open('scratch/r0.py').read()
H0='L342,986 L344,940 L338,880 L322,828 L290,788 L230,762'
G0="'632,950 L628,1010 L632,1052'"
HL="rep('d=\"M400,989 L384,988 L342,986 L326,996\"','d=\"M342,986 L326,996\"')"
assert H0 in src and G0 in src and HL in src
Hs={'H3':'L324,960 L306,910 L276,860 L230,815 L160,785','H4':'L300,972 L262,930 L224,880 L180,830 L110,795'}
Gs={'G1':"'640,900 L656,980 L652,1040'"}
src=src.replace("rep('L342,986 L384,988 L400,989","rep('L326,996 L342,986 L384,988 L400,989").replace("'L342,986 L344,940","'L326,996 L342,986 L344,940").replace(HL,"rep('<path id=\"coast.headland\" class=\"rm-s-decoration\" data-layer=\"decorations\" d=\"M400,989 L384,988 L342,986 L326,996\"/>\\n','')")
H0='L326,996 '+H0
Hs={k:'L326,996 '+v for k,v in Hs.items()}
for h in Hs:
  for g in Gs:
    open('scratch/try_r0.py','w').write(src.replace(H0,Hs[h]).replace(G0,Gs[g]))
    subprocess.run(['./mgpy','scratch/try_r0.py','A'],check=True)
    subprocess.run(['./mg','compose','54/2','--preview','--role','decorator'],check=True,stdout=subprocess.DEVNULL)
    im=Image.open('preview/map.png').convert('RGB'); im.crop((560,1500,1600,2640)).save(f'scratch/{h}{g}.png')
    print(h,g,[(x,y,im.getpixel((2*x+5,2*y+3))[2]) for x,y in ((334,1050),(410,1062),(444,1052),(444,1066),(446,1080),(446,1120),(700,1040),(740,1040),(780,1040))],flush=True)
