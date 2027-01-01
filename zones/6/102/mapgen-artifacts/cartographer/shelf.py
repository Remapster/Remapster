p='out/drawing.svg'; s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
rock="L841,721 L825,705 L817,687 L808,674 L780,674 L763,676"
r("L866,720 L845,727 L845,746 L845,767 L803,810","L866,720 L845,727 "+rock+" L768,706 L803,742 L824,739 L845,746 L845,767 L803,810")
r('L866,720 L845,727 L845,746"/>','L866,720 L845,727"/>\n<path id="wall-4" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M845,727 '+rock+'"/>')
open(p,'w',encoding='utf-8').write(s)
