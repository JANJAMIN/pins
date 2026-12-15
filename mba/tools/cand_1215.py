# 15.12.: Kandidaten I Love (Gewinner-Ausbau gewinner_2026-12-14 + Fangnetz), Teilphrasen-Check gegen ganze Wort_Datenbank
import re, sys, json
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
C=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
for k,s in C.items():
    ok=[];bad=[]
    for w in [w.strip() for w in s.split(',') if w.strip()]:
        t0=' '+' '.join(toks(w))+' '
        hit=[h for h in H if (t0 in h or h in t0) and len(h.strip())>2]
        (bad if hit else ok).append(w+('' if not hit else '['+hit[0].strip()+']'))
    print(k,len(ok),'OK:',', '.join(ok)); print('   DUP:',', '.join(bad))
