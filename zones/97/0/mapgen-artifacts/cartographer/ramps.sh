cd .
i=1
for b in "1120,998 1150,1030" "1180,1238 1216,1276" "866,1090 902,1126" "898,996 934,1032" "940,1144 976,1180" "984,1068 1020,1104" "1206,1120 1242,1156" "784,1210 820,1246"; do
 ./xi crop 97 0 ${b} --zoom 14 --maps texture:land,height:land,walkable:land --ruler --out scratch/ramp$i | grep sheet | tail -1
 i=$((i+1))
done
./mgpy - <<'P'
import glob
from PIL import Image
fs=[sorted(glob.glob(f'scratch/ramp{i}/sheet*.png'))[0] for i in range(1,9)]
ims=[Image.open(f).convert('RGB') for f in fs]
for k in (0,4):
    s=ims[k:k+4]; W=max(i.width for i in s); H=sum(i.height for i in s)
    o=Image.new('RGB',(W,H)); y=0
    for i in s: o.paste(i,(0,y)); y+=i.height
    o.save(f'scratch/ramps{k}.png'); print(o.size)
P
