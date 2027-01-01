# 01.01.2027: I Love - valentin_2027 (I Love My Wife/Husband/Girlfriend/Boyfriend/Fiance/Fiancee, EN .com+.co.uk H+D) + trend_2027-01-01 I-Love-Vorschlaege (Pancakes, Sour Candy, Popcorn, Croissants, Peanut Butter, Tartan, Cassettes)
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2027-01-01/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
def I(cl,ws,k,my=False): return [(cl,('I Love My ' if my else 'I Love ')+w.strip(),k) for w in ws.split(',') if w.strip()]
VAL=I('default','Wife,Husband,Girlfriend,Boyfriend,Fiance,Fiancee','Valentines Day, Couple Matching, Anniversary',my=True)
TRD=I('Food','Pancakes,Sour Candy,Popcorn,Croissants,Peanut Butter','Foodie, Snack Lover, Comfort Food')+I('Explore','Tartan,Cassettes','Retro Style, Nostalgia, Cozy Season')
# valentin_2027 nennt diese Texte explizit (spezifischere Zeile) -> nur exakter Text-Dubletten-Check (Teilphrase trifft nur DIC Wife/Husband = Woerterbuch-Design)
TX={K.norm(x) for r in wdb for x in r[1:2]}
VAL=[v for v in VAL if K.norm(v[1]) not in TX]
rowsV=build(VAL,new=False); rowsT=build(TRD)
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsV]
SETS={'ilA':(base,rowsV+rowsT),'ilAD':(dark(base),build(enD,new=False,tag='D'))}
for n,(cfg,rows) in SETS.items():
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['','']+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}0101_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows])
