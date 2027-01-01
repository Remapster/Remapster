p='out/drawing.svg'; s=open(p).read()
L={'ledge-9':'M762,823 L762,848 L760,870 L758,888 L752,900 L745,909',
'ledge-10':'M751,940 L756,937 L762,935 L762,912 L776,912',
'ledge-11':'M780,1102 L767,1103 L762,1112 L760,1123 L759,1135 L742,1136',
'ledge-12':'M749,1156 L766,1157 L783,1153'}
a='<path id="wall-11"'
assert s.count(a)==1 and 'ledge-9"' not in s
s=s.replace(a,''.join(f'<path id="{i}" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{d}"/>\n' for i,d in L.items())+a)
open(p,'w').write(s)
