import json,re
t=[r for r in json.load(open('cartographer.feedback.json'))['remarks'] if r['id']=='bamboo-walls'][0]['text']
def pts(s): return [(int(a),int(b)) for a,b in re.findall(r'\((\d+),(\d+)\)',s)]
sec={}
for m in re.finditer(r'^(\d+)\. (.*)$',t,re.M): sec[int(m[1])]=m[2]
L={}
for k in (1,2,3,4,5,6,8): L[str(k)]=pts(sec[k])
def split(s,*marks):
    r=[];
    for m in marks:
        i=s.index(m); r.append(s[:i]); s=s[i:]
    return r+[s]
a,b=split(sec[7],'and a closed thicket'); L['7']=pts(a); L['7t']=pts(b)
a,b,c=split(sec[9],'Inner side','A small closed'); L['9o'],L['9i'],L['9t']=pts(a),pts(b),pts(c)
a,b,c=split(sec[10],'East side','A closed thicket'); L['10w'],L['10e'],L['10t']=pts(a),pts(b),pts(c)
L['10e']=L['10e'][1:] if L['10e'][0]==L['10e'][1] else L['10e']
if __name__=='__main__':
    for k,v in L.items(): print(k,len(v),v[0],v[-1])
