import subprocess
def y(pts,x):
    for (a,b),(c,d) in zip(pts,pts[1:]):
        if a<=x<=c: return round(b+(d-b)*(x-a)/(c-a))
n=[(1071,1010),(1108,1009),(1126,1004),(1131,1010)]; s=[(1071,1038),(1108,1039),(1126,1044),(1131,1038)]
for i,x in enumerate(range(1091,1132,4),1):
    print(f'<path id="stair-{i}" data-layer="stairs" class="rm-s-stair" d="M{x},{y(n,x)} L{x},{y(s,x)}"/>')
