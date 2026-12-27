import re,math
p='out/decor.svg';s=open(p).read()
s=re.sub(r'<path id="castle-[^>]*/>\n?','',s)
h=1.5;L=math.hypot(20,17);dx,dy=20/L,17/L
# miter of the bend at (1158,949) and the diagonal's sides where they meet y=966
k=(1-dx*0-dy)/dx*h      # shift along y at the bend
side=h/dy               # horizontal half width of the diagonal at a fixed y
f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
def wall(m):            # m: y -> y, mirrored about 992 for the south
    P=[(1158,682),(1158+h,712),(1158+h,949-k),(1178+side,966),(1178-side,966),(1158-h,949+k),(1158-h,712)]
    return 'M'+' L'.join(f'{f(x)},{f(m(y))}' for x,y in P)+' Z'
C='class="rm-f-ink" data-layer="landmarks"'
new=f'''<path id="castle-wall-n" {C} d="{wall(lambda y:y)}"/>
<path id="castle-wall-s" {C} d="{wall(lambda y:1984-y if y!=682 else 1306).replace('1302','1306')}"/>
<path id="castle-wall-mid-n" {C} d="M1176.5,979 L1179.5,979 L1179.5,986 L1176.5,986 Z"/>
<path id="castle-wall-mid-s" {C} d="M1176.5,998 L1179.5,998 L1179.5,1005 L1176.5,1005 Z"/>
'''
i=s.index('<g id="ways-past"');j=s.index('</g>',i)
s=s[:j]+new+s[j:]
s=s.replace('712','712');open(p,'w').write(s);print(new)
