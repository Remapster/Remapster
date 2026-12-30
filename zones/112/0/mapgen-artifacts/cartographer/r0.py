import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
p='out/drawing.svg'; s=open(p).read()
def pts(t): return [tuple(map(int,a.split(','))) for a in t.split()]
def d(l,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in l)+(' Z' if z else '')
def getd(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def setd(i,v,attr=''):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*?)( d=")[^"]*"'%i,lambda m:m.group(1)+attr+m.group(2)+v+'"',s); assert n==1,i
def P(t): return pts(re.sub(r'[MLZ]','',t))
pits={
'wall-43':"549,891 556,889 559,884 559,876 567,876 569,887 568,899 565,901 565,908 571,915 568,926 571,933 566,939 560,939 550,938 550,926 548,920 554,914 555,910 551,906",
'wall-44':"550,949 562,949 565,949 570,955 568,963 565,966 565,972 571,980 568,990 569,1001 567,1012 559,1012 559,1004 556,1000 550,997 550,990 548,984 555,975 551,970 550,956 548,953",
'wall-45':"597,867 604,867 606,873 604,882 604,904 606,912 606,918 604,924 603,938 597,943 592,938 592,929 594,921 590,907 592,898 592,890 592,882",
'wall-46':"597,977 602,980 604,986 604,1004 606,1014 605,1021 600,1024 594,1014 592,1000 592,986 594,981",
'wall-47':"631,970 635,975 636,984 634,992 637,1008 637,1014 636,1024 635,1033 638,1044 636,1053 631,1057 625,1046 623,1032 624,1024 618,1004 622,992 624,985 628,975",
'wall-48':"656,849 664,849 668,856 668,869 667,875 664,878 660,877 656,870 656,860",
'wall-49':"690,867 698,867 700,874 700,882 702,891 702,908 700,914 696,917 693,914 690,907 690,900 687,889 688,878 688,874",
'wall-50':"692,1043 697,1046 700,1054 699,1064 697,1072 688,1072 687,1062 688,1053 688,1046",
'wall-ta51dd':"618,912 621,917 625,926 625,934 628,942 628,953 624,960 621,968 618,975 613,970 612,962 614,955 616,948 615,940 613,932 613,925 615,918",
'wall-t1f216':"629,881 634,884 636,890 636,908 634,914 631,916 629,913 625,905 624,890 625,884",
'wall-tbc40b':"660,886 665,887 667,893 668,909 667,921 667,932 668,940 666,946 662,948 660,943 656,933 655,924 651,914 655,905 656,890",
'wall-tefd66':"650,943 653,950 656,957 660,966 661,977 658,986 656,996 654,1003 650,1008 646,1002 644,995 645,986 648,978 648,968 645,958 646,950",
'wall-tb2e1a':"663,1003 668,1006 669,1014 668,1024 668,1032 664,1037 659,1037 656,1031 656,1020 659,1010",
'wall-t1282b':"682,911 685,917 689,925 690,932 685,941 682,945 679,939 678,931 678,924 680,916",
'wall-t9b6af':"695,940 699,943 701,950 700,960 703,968 703,977 699,984 699,1000 695,1006 690,1005 687,998 687,991 685,982 689,976 690,968 688,960 689,952 692,946",
}
pits={k:pts(v) for k,v in pits.items()}
# the field's edge between the pits
E={
'wall-t7ee2f':"549,891 541,888 534,893 534,901 531,905 522,909 519,917 529,924 533,930 534,937 534,938",
'wall-t88482':"534,951 533,958 529,964 519,971 522,979 531,983 534,987 535,995 541,1000 550,997",
'wall-t30145':"569,1001 577,1001 580,996 584,994 590,998 592,1000",
'wall-t8bbeb':"600,1024 598,1026 605,1033 609,1034 615,1026 619,1027 623,1032",
'wall-tb30b7':"631,1057 637,1065 646,1069 647,1071 651,1071 654,1073 655,1080",
'wall-td00fe':"624,840 622,847 615,849 616,853 613,859 609,858 607,855 602,858 604,867",
'wall-t647e0':"592,890 590,891 584,894 580,892 577,887 569,887",
'wall-t1d323':"758,845 751,847 748,852 750,862 747,866 747,872 745,873 742,873 737,868 731,867 729,859 723,854 718,853 714,856 710,870 703,870 700,874",
'wall-t7e1b3':"688,878 685,880 681,883 677,879 674,871 673,870 668,869",
'wall-51':"656,849 650,849 647,847 642,849 638,845 634,845 632,840",
'wall-t8da94':"663,1080 666,1075 677,1075 682,1077 688,1072",
'wall-52':"692,1043 693,1043 698,1034 706,1034 708,1031 714,1033 723,1033 728,1030 733,1033 739,1033 745,1027 744,1015 747,1011",
}
E={k:pts(v) for k,v in E.items()}
# floor: new outer ring through the walls' points and the pits' sides, old mesas' holes, minus pits
rings=[P(x) for x in getd('floor-1').split('Z') if x.strip()]
old=rings[0]
def seg(l,a,b):
    i,j=l.index(a),l.index(b); return l[i:j+1] if i<=j else l[i:]+l[:j+1]
east=seg(old,(747,1011),(759,852)) # south shore, east, north to the Uleguerand mouth
tail=seg(old,(759,852),(759,845))
# generous outline: straight across each edge pit, then the pits are cut out
ring=E['wall-t88482']+E['wall-t30145']+E['wall-t8bbeb']+E['wall-tb30b7']+E['wall-t8da94']+E['wall-52'][:-1]+east+tail[1:]+E['wall-t1d323'][1:]+E['wall-t7e1b3']+E['wall-51']+E['wall-td00fe']+E['wall-t647e0']+E['wall-t7ee2f']
outer=Polygon(ring); assert outer.is_valid
holes=[Polygon(r) for r in rings[1:]]
mesas=[h for h in holes if h.area>1500 and h.centroid.x>720]
print('mesas',len(mesas))
f=outer.difference(unary_union(mesas+[Polygon(v) for v in pits.values()]))
print(f.geom_type,[g.area for g in getattr(f,'geoms',[f])])
if f.geom_type!='Polygon': f=max(f.geoms,key=lambda g:g.area)
R=lambda r:[(round(x),round(y)) for x,y in list(r.coords)[:-1]]
off=[c for r in [f.exterior,*f.interiors] for c in r.coords if any(abs(v-round(v))>1e-6 for v in c)]; print('off grid',off)
setd('floor-1',' '.join(d(R(r),True) for r in [f.exterior,*f.interiors]))
def new(i,l,z,attr=''): return f'<path id="{i}" class="rm-s-wall" data-layer="walls"{attr} d="{d(l,z)}"/>\n'
add=''
for k,v in pits.items():
    assert Polygon(v).is_valid,k
    if '-t' in k: setd(k,d(v,True),' data-pit="1"')
    else: add+=new(k,v,True,' data-pit="1"')
for k,v in E.items():
    if '-t' in k: setd(k,d(v))
    else: add+=new(k,v,False)
g=s.index('<g id="crevasse-field"'); e=s.index('</g>',g); s=s[:e]+add+s[e:]
un=[f'wall-{n}' for n in [*range(22,29),*range(31,43)]+[]]+['wall-t5adc2']
for i in un: setd(i,getd(i),' data-unreached="1"')
setd('wall-33',d(pts("1344,983 1337,980 1329,978 1327,970 1325,962 1328,950 1337,940 1342,937 1354,939 1357,945 1363,950 1367,959")))
s,n=re.subn(r'<path id="wall-34"[^>]*/>\n','',s); assert n==1
open(p,'w').write(s)
ks=list(pits)
D=sorted((round(Polygon(pits[a]).distance(Polygon(pits[b])),1),a,b) for i,a in enumerate(ks) for b in ks[i+1:]); print(D[:14])
