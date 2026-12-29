import re
from PIL import Image
p=[l for l in open('scratch/v.txt').read().split() if l.endswith('.png')][0]
a=Image.open(p).convert('RGB').resize((1000,1000))
i=Image.open('views/walls-all-halls.png').convert('RGB');s=i.size[0]/512
b=i.crop([int(k*s) for k in (190,295,250,338)]).resize((1200,860))
W=Image.new('RGB',(2200,1000));W.paste(a,(0,0));W.paste(b,(1000,0));W.save('scratch/f.png')
r=open('out/report.md').read()
r=r.replace("ledges on the wall blocks of the west hall, and","the tops of the wall blocks of the west hall, and").replace("They take 26 yalm high tops and the like out of the count, not ways people walk.","They take high tops out of the count, not ways people walk. The low terraces of the west hall (166 and 168 yalm) stay as floor.")
r=r.replace("99.3 %","99.0 %").replace("two ledges in the west hall.","two wall tops in the west hall.")
i=r.index("## Unsure")
r=r[:i]+"""## Unsure

- The strips of floor past the corners of both halls. The data counts them as reached, but the four seen in 3D lie outside the wall; the others are judged by their shape. They are left in the picture, and the handoff asks for the wall to close across them.
- The low terraces of the west hall. They are kept because they join the ledge beside the ramp, 1.5 to 2 yalm higher; the game map does not draw them, and nobody walked there to check. The floor the data has under them is buried and stays hidden.
- The wall tops at 175 and 178 yalm in the west hall. The data says players reach them; they are judged as no floor by their height.
"""
open('out/report.md','w').write(r)
