p='out/report.md';L=open(p).read().split('\n')
for i,l in enumerate(L):
    if l.startswith('- drops'): L[i]='- drops: 64 spots of at most 1.6 yalms and 2.5 long, small pieces along the walls and at the column bases; W-05 and W-08 give those no line. 19 more, up to 6.1 yalms, have a drawn wall just beside them; the 6.1 ones are at the narrow doorways.'
    if l.startswith('- The four blind'): L[i]='- The four blind doors, at (1120, 896), (928, 1152), (1056, 960) and (992, 1088), are drawn as plain wall, as on the game map. In 3D each is a closed double door. The data of this map has no floor behind them and lists no door there; whether one ever opens in the game cannot be seen from it.'
open(p,'w').write('\n'.join(L))
