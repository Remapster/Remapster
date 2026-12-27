import json,subprocess
o={l['id']:l for l in json.loads(subprocess.check_output(['git','show','HEAD:labels.json']))['labels']}
n={l['id']:l for l in json.load(open('out/labels.json'))['labels']}
print(set(o)==set(n),[i for i in o if o[i]==n[i]])
