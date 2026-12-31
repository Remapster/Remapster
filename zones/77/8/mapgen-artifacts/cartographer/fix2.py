p='scratch/draw.py'; s=open(p).read()
for a,b in [
 ("H1195 V{y-10} H1221 V{y} H1323","H1323"),("H1221 V{e+10} H1195 V{e} H1093","H1093"),
 ("H1195 V{e+10} H1221 V{e} H1323","H1323"),("V1011 H1589 V1037 H1579 V1139","V1139")]:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
p='scratch/fix.py'; s=open(p).read()
i=s.index(" dict(id='blind-doors'"); j=s.index("\n",i)
s=s[:i]+""" dict(id='shut-doors',**{'for':['editor','reviewer']},text='The bays in the west walls of the north hall (1088, 768) and the south hall (1088, 1280) are doorways with a shut double door in the 3D view. The data names no door and no exit there, and no floor behind, so they are drawn closed. If one of them opens in the game, it needs an opening. The five other bays in the traced lines, in the north and south walls of these two halls and the east wall of the east hall, lie behind a solid wall with a half column in front, so they are left out.'),"""+s[j:]
s=s.replace("- Half columns at the walls,","- Five bays that the data has behind solid walls: north and south in the north and south hall, east in the east hall.\\n- Half columns at the walls,".replace('\\n','\n'))
open(p,'w').write(s)
