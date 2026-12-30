import subprocess,re
from PIL import Image
src=open('scratch/r0.py').read()
H0='L342,986 L344,940 L338,880 L322,828 L290,788 L230,762'
G0="'632,950 L628,1010 L632,1052'"
HL="rep('d=\"M400,989 L384,988 L342,986 L326,996\"','d=\"M342,986 L326,996\"')"
assert H0 in src and G0 in src and HL in src
Hs={'H1':'L342,986 L322,944 L296,890 L262,842 L214,804 L150,782'}
Gs={'G4':"'636,900 L644,970 L648,1030 L656,1066'",'G5':"'636,900 L644,970 L648,1030 L656,1066'",'G6':"'636,900 L644,970 L648,1030 L656,1066'"}
base=src
for h in Hs:
  for g in Gs:
    src=base
    if g=='G3': src=src.replace("('M704,1078 L684,1088 L652,1086','M652,1086 L684,1088'","('M704,1078 L684,1088','M684,1088'")
    else:
        src=src.replace("('M704,1078 L684,1088 L652,1086','M652,1086 L684,1088'","('M704,1078 L684,1088 L668,1088','M668,1088 L684,1088'")
    if g=='G5': src=src.replace("'d=\"M342,986 L326,996\"'","'d=\"M480,1000 L440,990 L400,989 L384,988 L342,986 L326,996\"'")
    if g=='G6': src=src.replace("L342,986 L322,944 L296,890 L262,842 L214,804 L150,782","L342,986 L384,988 L400,989 L440,990 L480,1000 L478,994 L440,984 L400,982 L342,978 L322,944 L296,890 L262,842 L214,804 L150,782").replace("'d=\"M342,986 L326,996\"'","'d=\"M480,1000 L440,990 L400,989 L384,988 L342,986 L326,996\"'")
    open('scratch/try_r0.py','w').write(src.replace(H0,Hs[h]).replace(G0,Gs[g]))
    subprocess.run(['./mgpy','scratch/try_r0.py','A'],check=True)
    subprocess.run(['./mg','compose','54/2','--preview','--role','decorator'],check=True,stdout=subprocess.DEVNULL)
    im=Image.open('preview/map.png').convert('RGB'); im.crop((560,1500,1600,2640)).save(f'scratch/{h}{g}c.png')
    print(h,g,[(x,y,im.getpixel((2*x+5,2*y+3))[2]) for x,y in ((334,1050),(410,1062),(444,1052),(444,1066),(446,1080),(446,1120),(700,1040),(740,1040),(780,1040))],flush=True)

    import shutil; shutil.copy('preview/map.svg',f'scratch/{g}.svg')
