# N treads round (1024,1024), from the shaft's circle (r 20) to the outer wall (r 53)
import math,sys
N=int(sys.argv[1])
for k in range(N):
    t=math.radians(2.8+360/N*k); p=lambda r:(1024+r*math.sin(t),1024-r*math.cos(t))
    print('<path id="stair-%d" data-layer="stairs" class="rm-s-stair" d="M%.1f,%.1f L%.1f,%.1f"/>'%(k+1,*p(20),*p(53)))
