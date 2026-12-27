import re
f='out/drawing.svg'; s=open(f).read()
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',t)]
D=lambda p:'M'+' L'.join(f'{a},{b}' for a,b in p)
def setd(i,p):
    global s
    s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]*',lambda m:m[1]+D(p),s); assert n==1,i
fl=re.search(r'id="floor-1"[^>]* d="([^"]*)"',s)[1]; rings=[P(r) for r in fl.split('Z') if r.strip()]
def floor(old,new):
    for k,r in enumerate(rings):
        for o,n in ((old,new),(old[::-1],new[::-1])):
            if o[0] in r:
                i=r.index(o[0]); q=r[i:]+r[:i]
                if q[:len(o)]==o: rings[k]=n+q[len(o):]; return
    raise SystemExit(f'floor: not found {old}')
# F006: the wall goes along the foot of the bank
floor(P("843,509 872,500 877,486 901,485"),P("843,509 846,524 860,518 872,518 888,508 893,486 901,485"))
setd('wall-t26eea',P("782,448 782,460 771,467 778,477 783,502 794,516 820,509 843,509"))
setd('wall-t7d1ef',P("893,486 901,485 925,489 946,512 980,508 1005,521 1016,535 1031,551 1032,561 1027,570 1027,592 1030,606"))
setd('ledge-t9922f',P("843,509 846,524 860,518 872,518 888,508 893,486"))
foot=P("766,841 773,838 781,846 774,857 774,877 762,891 740,893")
floor(P("740,905 741,879 760,866 766,841"),P("740,905")+foot[::-1])
setd('wall-16',P("774,1012 763,1000 761,980 768,952 761,936 744,925 740,905 740,893"))
setd('wall-tcdb8d',P("766,841 764,821 752,812 762,802"))
setd('ledge-tfa5e9',foot)
foot=P("923,899 902,901 892,914 890,930 883,947 898,954")
floor(P("925,888 922,914 905,925 899,942 897,969"),P("925,888")+foot+P("897,969"))
setd('wall-tc6950',P("911,770 909,782 916,797 902,813 897,823 896,846 922,868 925,888 923,899"))
setd('wall-td2173',P("898,954 897,969 902,1000 920,1029"))
setd('ledge-tb0ebe',foot)
foot=P("894,1092 901,1094 909,1102 902,1114 901,1132 887,1151 868,1148")
floor(P("894,1092 889,1122 872,1133 868,1148"),foot)
setd('wall-tde0f9',P("794,1019 811,1021 826,1027 844,1027 857,1012 867,1012 882,1032 891,1054 894,1092"))
setd('wall-t59243',P("868,1148 869,1170 890,1190 897,1206 888,1238 889,1254 898,1268 886,1287"))
setd('ledge-7',foot)
# the fifth bank, F-5
floor(P("766,693 756,667 743,661 740,650 740,622"),P("766,693 772,680 771,665 766,654 758,646 748,645 740,640 740,622"))
setd('wall-tbadca',P("759,726 766,713 766,693 772,680"))
setd('wall-t1108c',P("772,680 771,665 766,654 758,646 748,645 740,640 740,622 750,606 768,592 767,567 760,553 762,536 772,521"))
# the feet are walls now
for a in ('t9922f','tfa5e9','tb0ebe'): s=s.replace(f'id="ledge-{a}"',f'id="wall-{a}"')
nums=[int(x) for x in re.findall(r'id="wall-(\d+)"',s)]; s=s.replace('id="ledge-7"',f'id="wall-{max(nums)+1}"')
# F001
setd('ledge-tf06ad',P("938,667 935,631 941,620 931,610 906,600 877,602 866,600 858,613 862,628 859,666 871,675 882,674 903,680"))
# F005, F002
L=[('north-chamber','ledge-9',"946,512 937,514 935,530 924,544 909,551 891,551 880,546"),
('north-chamber','ledge-10',"765,939 774,935 786,935 795,926 804,916 808,906 808,894 803,881"),
('north-chamber','ledge-11',"905,854 896,857 875,858 864,868 857,880 855,892 858,906"),
('middle-chamber','ledge-12',"891,1191 903,1191 917,1189 925,1179 934,1168 937,1157 935,1144 930,1137"),
('north-chamber','ledge-13',"765,594 774,602 788,603 797,610 805,620 809,632 807,644 803,652"),
('south-east-tunnels','ledge-14',"1332,1425 1341,1423")]
for a,i,p in L:
    s,n=re.subn(rf'(<g id="{a}".*?)(</g>)',lambda m:m[1]+f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(P(p))}"/>\n'+m[2],s,count=1,flags=re.S); assert n==1
s=s.replace(fl,' '.join(D(r)+' Z' for r in rings))
open(f,'w').write(s)
