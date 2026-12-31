p='out/drawing.svg'; s=open(p).read()
N="M988,812 L1003,804 L1018,803 L1026,818 L1037,821 L1043,834 L1051,831 L1060,828"
S="M994,842 L1001,835 L1008,836 L1013,844 L1019,844 L1025,838 L1030,848 L1037,856 L1052,859 L1060,861"
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rev=lambda d:' L'.join(reversed(d[1:].split(' L')))
# floor: split at the rocks
a=s.index('<path id="floor-1"'); b=s.index('/>',a)
f=s[a:b]
g=f.replace('d="M988,768 L988,785 L991,800 L987,816 L989,830 L994,844','d="M994,842 L994,844')
g=g.replace(' L1060,861 L1062,845 L1059,818 L1057,808 L1062,786 L1060,768 Z',' L'+' L'.join(rev(S).split(' L')[:-1])+' Z')
assert g.count('L1052,859')==1 and '988,768' not in g
s=s[:a]+g+s[b:]
sub('<path id="wall-t4b64a" class="rm-s-wall" data-layer="walls" d="M988,768 L988,785 L991,800 L987,816 L989,830 L994,844',
 '<path id="floor-6" class="rm-f-floor_field" data-layer="floor-L0" d="M988,768 L988,785 L991,800 L'+N[1:]+' L1059,818 L1057,808 L1062,786 L1060,768 Z"/>\n'
 '<path id="wall-2" class="rm-s-wall" data-layer="walls" d="M988,768 L988,785 L991,800 L988,812"/>\n'
 f'<path id="wall-3" class="rm-s-wall" data-layer="walls" d="{N}"/>\n'
 f'<path id="wall-4" class="rm-s-wall" data-layer="walls" d="{S}"/>\n'
 '<path id="wall-t4b64a" class="rm-s-wall" data-layer="walls" d="M994,842 L994,844')
sub('L1057,808 L1059,818"/>','L1057,808 L1059,818 L1060,828"/>')
sub('d="M1059,818 L1062,845 L1060,861 L1061,882','d="M1060,861 L1061,882')
open(p,'w').write(s)
