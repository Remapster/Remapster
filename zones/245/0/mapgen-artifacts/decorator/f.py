for p in ('out/handoff.json','out/replies.json'):
    s=open(p).read(); assert 'about 25 px' in s; open(p,'w').write(s.replace('about 25 px','about 28 px'))
