import json
from PIL import Image
im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
for n,p in dict(H5=(1024,576),D8=(512,960),L8=(1536,960),F12=(768,1536),J12=(1280,1536),H8w=(1013,1079),H8e=(1035,1079),land=(700,700),land2=(1300,700),floor=(1024,900)).items():
    print(n,[im.getpixel((int((p[0]+d)*k),int((p[1]+d)*k))) for d in (0,4)])
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='shafts-are-pits':
        e['id']='shafts-are-light'
        e['applies_to']={'box':[495,559,1553,1553]}
        e['text']="Remark light-shafts-not-brown: the six openings in the middle of the round halls (H-5, D-8, L-8, F-12, J-12, H-8) are light shafts. They have a closed outline, no floor and no pit mark, so the colour of the land outside shows in them on purpose. Add no brown and no other fill. Under the north tower lies a second ring 16 yalm down; it lies wholly under the upper one and is not drawn."
    if e['id']=='middle-shaft-platform':
        e['text']="The walkable data has a small round platform with a walkway from the south inside the middle shaft, so the outline of the light shaft goes round it and the platform is floor. stops.geojson counts it as not reached. The texture shows only a ring and two rails there. The game map draws a plain ring."
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
