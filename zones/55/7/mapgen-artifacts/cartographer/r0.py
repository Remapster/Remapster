import json,re
p='out/drawing.svg'; s=open(p).read()
for i in ('ledge-4','ledge-5'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='wreck-stairs')
e['for']=['decorator','reviewer']
e['text']=("Stairs on the wreck's deck: two flights side by side at about (795,1299) and (799,1308), up to the fore deck, and one at (767,1311), up to the aft deck. "
"The short ledge at (776,1324) is the front of the aft deck and the one line across the ship. "
"The last step, up to the stern platform at about (748,1327), is 1.3 yalms high and has no ledge and no stairs, on purpose (ticket-2026-12-31, W-05, Z-01): ledge-4 and ledge-5, which F001 had asked for, are taken out. "
"For the decorator: stair.wreck-10 and stair.wreck-11 go too. Rails, masts and hatches are left out.")
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
p='out/report.md'; r=open(p).read()
a=r.index('# Cart'); b=r.index('## Drawn')
r='''# Cartographer's report, 55/7 Ilrusi Atoll, regeneration ticket, r0

## This round
- ticket-2026-12-31, done for the cartographer's part: ledge-4 and ledge-5 at the wreck's stern are taken out, and ledge-3 stays as the one line across. The step there is 1.3 yalms high (9.7 to 11.0) and the game map draws no line on it, so W-05 asks for none.
- This takes back what F001 of the last run had asked for. The remark goes before it.
- stair.wreck-10 and stair.wreck-11 are the decorator's; the handoff names them.

Nothing else in the drawing is changed.

'''+r[b:]
r=r.replace("and the rails, hatches and mast feet on the deck.","and the rails, hatches and mast feet on the deck.\n- The last step up to the wreck's stern platform: no line.")
open(p,'w').write(r)
