import json,re,math
p='out/decor.svg'; s=open(p).read()
nw="M961 922 C974 933 984 941 993 949 C1002 955 1011 962 1016.8 974.6 M956 927 C969 938 979 946 988 954 C992 965 998 976 1008.6 982.8"
w="M931.5 1012 C948 1009 960 1005 972 1000 C982 995 994 992 1007.3 993 M933 1018 C949 1015 962 1011 973 1006 C985 1007 1000 1008 1012 1002"
def mir(d):
    n=[0]
    def f(m):
        n[0]+=1
        return f"{2048-float(m[0]):g}" if n[0]%2 else m[0]
    return re.sub(r'[\d.]+',f,d)
for i,d in dict(nw=nw,w=w,ne=mir(nw),e=mir(w)).items():
    s,k=re.subn(rf'(<path id="dome-rib-{i}"[^>]* d=")[^"]*',lambda m:m[1]+d,s); assert k==1
for i in 'we':
    s,k=re.subn(rf'(<circle id="plinth-south-terrace-{i}"[^>]* r=")6"',r'\g<1>4.5"',s); assert k==1
    s,k=re.subn(rf'(<circle id="plinth-south-terrace-{i}-in"[^>]* r=")2"',r'\g<1>1.5"',s); assert k==1
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p)); L={l['id'][-4:]:l for l in d['labels']}
a,b=L['z3m0'],L['z3m4']
T=80; ax=round(1100.2+T*math.cos(math.radians(237)),1); ay=round(1108.2+T*math.sin(math.radians(237)),1)
b['anchor']['map']=[ax,ay]; b['arrow']={'angle':237.0,'gap':-T,'length':32}
b['label']={'align':'center','offset':[round(1230-ax,1),round(1477-ay,1)],'text':"The Shrine\nof Ru'Avitau",'valign':'top'}
b['leader']={'points':[[round(x-ax,1),round(y-ay,1)] for x,y in [(1106,1081),(1166,1122)]],'shape':'straight','start':'dot','attach':'top'}
a['label']['text']=''
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
