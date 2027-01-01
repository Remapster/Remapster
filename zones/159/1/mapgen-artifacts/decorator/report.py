p='out/report.md'
s=open(p).read()
a=s.index('# Decorator'); b=s.index('The decor as a whole:')
new='''# Decorator, map 159/1, round r0 (regeneration ticket of 2026-12-31)

This round:

- garden-bank-ledge: the pond's edge in F-10 follows the cartographer's two new ledges, through (736,1299), (741,1303), (742,1304) in the west and (800,1299), (795,1303), (794,1304) in the east. The old corners at (742,1305) and (794,1305) are gone. In the preview the colour ends on the ledges, with no gap and nothing past them.
- Nothing else of the decor or the labels changed. The ledges have no one-way arrow: the slope in the same hall leads back up (E-09).

'''
open(p,'w').write(s[:a]+new+s[b:])
