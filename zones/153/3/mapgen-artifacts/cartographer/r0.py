p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# floor-1: split at the shelf
r('L897,823 L902,813 L916,797 L909,782 L911,770 L924,767','L897,823 L902,813 L893,816 L894,805 L881,818 @@ L924,767')
i=s.index(' @@ L924,767'); j=s.index(' L881,818 L870,813',i)
east=s[i+4:j]; s=s[:i]+s[j+len(' L881,818'):]
assert east.endswith('L907,762 L907,777 L900,785 L892,786 L888,797 L894,805'),east
east=east[:-len(' L907,777 L900,785 L892,786 L888,797 L894,805')]+' L907,779'
r('<path id="floor-2"','<path id="floor-9" class="rm-f-floor_field" data-layer="floor-L0" d="M911,770 '+east.strip()+' Z"/>\n<path id="floor-2"')
# shelf wall
r('d="M911,770 L909,782 L916,797 L902,813 L897,823','d="M902,813 L897,823')
r('id="ledge-8"','id="wall-28"')
# cliff top
a=s.index('<path id="floor-4"'); b=s.index('\n',a); s=s[:a]+s[b+1:]
r(' data-unreached="1"','')
# hall step
r('<g id="middle-chamber" data-name="Middle chamber">\n','<g id="middle-chamber" data-name="Middle chamber">\n<path id="ledge-15" class="rm-s-wall" data-layer="walls" d="M888,1047 L895,1044 L904,1042 L908,1037 L912,1032 L916,1030 L920,1029"/>\n')
open(p,'w').write(s)
