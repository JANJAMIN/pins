# python3 wdb_1204.py <start_nr> <batch8> <kind> <file>  -> JSON rows fuer Wort_Datenbank
import json, sys
n=int(sys.argv[1]); b=sys.argv[2]; kind=sys.argv[3]; R=json.load(open(sys.argv[4])); D=sys.argv[5] if len(sys.argv)>5 else '2026-12-04'; out=[]
for r in R:
    if kind=='il': row=[r['shirt_text'],r['kernwort'],'ilove','I Love EN',r['cluster']]
    elif kind=='gem': row=[r['id'],r['id'].split()[1],'gem','Gemini','alle 6']
    else:
        st=r['style']; fam={'stack':'Spruch','minimal':'Paar' if r['id'].startswith('PAIR') else 'Minimal','sunset_year':'Geburtsjahr'}.get(st,st)
        if r['id'].startswith('STACK Val'): fam='Valentinstag'
        txt=' '.join(x if isinstance(x,str) else x[0] for x in (r['params'].get('lines') or r['params'].get('words') or [r['title']]))
        if st=='stack': txt=' '.join(l[0] for l in r['params']['lines']).title()
        mk='alle 6' if r['markets']==['.com','.co.uk','.de','.fr','.it','.es'] else ' '.join(r['markets'])
        row=[r['id'],txt if st!='sunset_year' else r['title'].split(' ')[0]+' '+r['id'].split()[2],st,fam,mk]
    out.append(['W%05d'%n]+row+['hochgeladen '+b,D]); n+=1
print(json.dumps(out,ensure_ascii=False))
