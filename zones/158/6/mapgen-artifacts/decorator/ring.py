import math
for i in range(36):
    a=math.radians(10*i); s,c=math.sin(a),-math.cos(a)
    print('<path id="stair-%d" data-layer="stairs" class="rm-s-stair" d="M%g,%g L%g,%g"/>'%((i+12,)+tuple(round(1024+r*k,1) for r in (19,51) for k in (s,c))))
