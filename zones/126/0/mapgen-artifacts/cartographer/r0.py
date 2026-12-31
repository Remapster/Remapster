import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
N='L535,651 L556,652 L563,658 L565,683 L583,684 L593,686 L597,697 L600,713 L606,723 L613,722 L622,713 L629,696 L641,690 L682,683 L685,660 L691,652 L737,659 L755,644 L749,608 L749,588 L757,588 L757,606 L766,627 L778,624 L798,627 L839,620 L849,622 L852,637 L851,650'
S='L844,630 L830,628 L815,636 L811,648 L797,654 L789,659 L779,680 L758,688 L731,684 L723,670 L706,661 L695,660 L692,666 L691,687 L684,692 L670,693 L654,701 L656,711 L652,728 L654,739 L670,748 L691,751 L691,758 L663,752 L646,752 L620,749 L602,747 L596,742 L592,729 L588,695 L562,692 L557,688 L556,664 L541,660 L526,660 L510,660'
# floor-1 without the cave and without the tunnel piece
rep('fill-rule="evenodd" d="M510,652 '+N+' L856,661 L852,682','fill-rule="evenodd" d="M851,650 L856,661 L852,682')
rep('L845,643 '+S+' Z M874','L845,643 Z M874')
TN='L1181,1037 L1194,1036 L1224,1034 L1226,1036'
TS='L1209,1044 L1202,1042 L1187,1045 L1174,1043'
i=s.index('id="floor-1"'); j=s.index('/>',i)
f=s[i:j]
a='L1144,1035 L1181,1037 L1224,1034 L1234,1047'; b='L1223,1044 '+TS+' L1155,1047'
assert f.count(a)==1 and f.count(b)==1
west_start=f.index(a); 
head,rest=f.split(a); mid,tail=rest.split(b)
cave='M1226,1036 L1234,1047'+mid+'L1223,1044 Z'
f=head+'L1144,1035 L1174,1037 L1174,1043 L1155,1047'+tail
s=s[:i]+f+s[j:]
new=('/>\n<path id="floor-5" class="rm-f-floor_field" data-layer="floor-L0" d="%s"/>'
 '\n<path id="floor-6" class="rm-f-paper" data-layer="floor-L0" d="M1174,1037 %s L1223,1044 %s Z"/>')%(cave,TN,TS)
j=s.index('/>',i); s=s[:j]+new+s[j+2:]
# tunnel sides
W='class="rm-s-wall" data-layer="walls" '; T='class="rm-s-trail" data-layer="walls" '
i=s.index('<path id="wall-t14cca"'); j=s.index('/>',i)+2; w=s[i:j]
h,t=w.split(' L1181,1037 L1224,1034 L1234,1047')
s=s[:i]+h+' L1174,1037"/>\n<path id="wall-t14cca-2" '+T+'d="M1174,1037 '+TN+'"/>\n<path id="wall-t14cca-3" '+W+'d="M1226,1036 L1234,1047'+t+s[j:]
i=s.index('<path id="wall-tbadb1"'); j=s.index('/>',i)+2; w=s[i:j]
h,t=w.split(' L1187,1045 L1202,1042 L1209,1044 L1223,1044 ')
s=s[:i]+h+'"/>\n<path id="wall-tbadb1-2" '+T+'d="M1174,1043 L1187,1045 L1202,1042 L1209,1044 L1223,1044"/>\n<path id="wall-tbadb1-3" '+W+'d="M1223,1044 '+t+s[j:]
# chains
i=s.index('</g>\n<g id="coast"')
s=s[:i]+'<path id="chain-wall-1" '+W+'d="M853,815 L872,826 L922,840 L940,850"/>\n<path id="chain-wall-2" '+W+'d="M1093,959 L1143,1000"/>\n'+s[i:]
# north-west cave
rep('<path id="floor-2" class="rm-f-floor_field"','<path id="floor-7" class="rm-f-paper" data-layer="floor-L0" d="M510,652 '+N+' L845,643 '+S+' Z"/>\n<path id="floor-2" class="rm-f-paper"')
rep('<path id="wall-te125b" '+W+'d="M510,652 '+N+' L856','<path id="wall-te125b" '+T+'d="M510,652 '+N+'"/>\n<path id="wall-te125b-2" '+W+'d="M851,650 L856')
rep('<path id="wall-t741ad" '+W,'<path id="wall-t741ad" '+T)
# F007
rep('M756,727 L768,727','M754,732 L768,727'); rep('M756,809 L768,809','M754,804 L768,809')
open(p,'w').write(s)
