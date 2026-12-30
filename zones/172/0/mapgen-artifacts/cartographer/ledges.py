p='out/drawing.svg'; s=open(p).read()
def L(i,d): return f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n'
canal=(L('ledge-1','M1013,859 L1013,855 L1016,851 L1020,848')+L('ledge-2','M1013,869 L1013,875 L1018,880')
 +L('ledge-3','M971,859 L971,853 L969,849 L965,848')+L('ledge-4','M971,869 L971,873 L968,876 L965,877'))
ww=L('ledge-5','M1013,797 L1013,792 L1019,787')+L('ledge-6','M1013,806 L1013,811 L1018,816')
for a,new in (('</g>\n<g id="water-work"',canal),('</g>\n<g id="brick-halls"',ww)):
    assert s.count(a)==1 and new not in s
    s=s.replace(a,new+a)
open(p,'w').write(s)
