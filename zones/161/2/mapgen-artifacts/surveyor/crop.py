from PIL import Image
import sys
im=[Image.open(f'views/walls-all-{n}.png').convert('RGB') for n in ('halls','crossings','west-underpass')]
o=Image.new('RGB',(2100,700))
for k,i in enumerate(im):
    s=i.width/512;o.paste(i.crop([int(v*s) for v in(165,180,300,315)]).resize((700,700)),(700*k,0))
o.save(sys.argv[1])
