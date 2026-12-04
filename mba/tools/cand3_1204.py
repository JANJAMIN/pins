import json, re, sys
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')] 
H=[' '+' '.join(toks(x))+' ' for r in wdb for x in r]
R=json.load(open('/tmp/kt/il/cand_ok.json'))
drop={'Turkish Vans','Xolos','Lynx','Folk Music','Soul Music','Herbal Tea'}
out={}
for cl,ws in R.items():
    ok=[]
    for w in ws:
        if w in drop: continue
        t=' '+' '.join(toks(w))+' '
        hit=[h for h in H if (t in h or h in t) and len(h.strip())>2]
        if hit: print('  dup',w,'~',hit[0].strip()); continue
        ok.append(w)
    out[cl]=ok; print(cl,len(ok),ok)
json.dump(out,open('/tmp/kt/il/cand_ok2.json','w'))
