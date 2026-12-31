# px in a view -> map px of the ground (h=0): proj.py view.png-json u v (in 1000-wide view px)
import json,sys,math
j=json.load(open(sys.argv[1]));W,H=j['size'];x,y=j['at_px'];h=j['eye_world_xnh'][2]
f=W/2/math.tan(math.radians(j['fov']/2));yaw=math.radians(j['yaw']);p=math.radians(j['pitch'])
for a in sys.argv[2:]:
    u,v=map(float,a.split(','));r=(u-W/2)/f;d=(v-H/2)/f
    fw=math.cos(p)+d*math.sin(p); up=math.sin(p)-d*math.cos(p)
    t=-h/up; F=fw*t*2.4;R=r*t*2.4
    print(a,'->',round(x+F*math.sin(yaw)+R*math.cos(yaw)),round(y-F*math.cos(yaw)+R*math.sin(yaw)))
