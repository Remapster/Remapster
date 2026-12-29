s=open('scratch/write.py').read()
a='Right: data-covered="no" on floor-3, floor-4 and floor-5 (E-03, Z-01). floor-2, in the west, may stay dashed: the deck of 93/4 lies over it.'
assert a in s
s=s.replace(a,'The one in the west (floor-2) comes out into the open hall of 93/3, past the deck of 93/4, and 93/12 draws its two ways into that hall solid. Right: data-covered="no" on the four (E-03, Z-01).')
assert 'Also in: I-8, I-9, H-10.' in s
s=s.replace('Also in: I-8, I-9, H-10.','Also in: H-7, I-8, I-9, H-10.')
open('scratch/write.py','w').write(s)
