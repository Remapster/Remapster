./mg compose 164/1 --preview | tail -3
for b in "900,850 960,970" "1100,820 1260,880" "1040,980 1200,1220" "895,1110 960,1220"; do ./xi crop 164/1 $b --zoom 6 --maps map | tail -1; done
python3 - <<'P'
from PIL import Image
import glob
f=[Image.open(f'views/map-{n}-x6.png').convert('RGB') for n in ('900-850-960-970','895-1110-960-1220','1040-980-1200-1220','1100-820-1260-880')]
im=Image.new('RGB',(1940,1810))
im.paste(f[0],(0,0));im.paste(f[1],(0,740));im.paste(f[2],(400,0));im.paste(f[3].resize((570,214)),(1365,0))
im.save('views/look.png')
P
