import re
from PIL import Image,ImageDraw
I=Image.open('views/chamber-tex-312-240-48.png').convert('RGB');D=ImageDraw.Draw(I)
for d in re.findall(r' d="([^"]+)"',open('views/walls-all.svg').read()):
    p=[((float(x)/4-312)*25+34,(float(y)/4-240)*25+34) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    if len(p)>1: D.line(p,fill='magenta',width=4)
I.crop((200,400,1060,860)).save('scratch/o.png')
