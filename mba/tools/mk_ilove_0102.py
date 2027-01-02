# 02.01.2027: I Love - trend_2027-01-02 I-Love-Vorschlaege + gewinner Stufe 1 (LARP) + Valentin Haustier, EN .com+.co.uk, hell (+ dunkel fuer starke)
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2027-01-02/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
def I(cl,ws,k,my=False): return [(cl,('I Love My ' if my else 'I Love ')+w.strip(),k) for w in ws.split(',') if w.strip()]
TRD=(I('Food','Dark Chocolate,Pistachio,Pistachios,Homemade Soup,Hot Cocoa Nights','Foodie, Sweet Tooth, Comfort Food')
    +I('Explore','Biathlon,Sled Dogs,Cross Country Skiing,Snow Days,Chess Puzzles','Winter Hobby, Nerd Humor, Cozy Season')
    +I('Explore','Cursive,Handwritten Letters','Retro Style, Pen Pal, Nostalgia')+I('Explore','Weather Radar,Cloud Watching','Weather Nerd, Storm Chaser, Science Fan')
    +I('Explore','Larping,Tabletop RPGs,Fantasy Faires,Knitting Nights','Hobby Community, Game Night, Weekend Fun')
    +I('Pets','Sled Dog,Husky Pack','Dog Mom, Dog Dad, Pet Lover',my=True))
rowsT=build(TRD)
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsT]
SETS={'ilB':(base,rowsT),'ilBD':(dark(base),build(enD,new=False,tag='D'))}
for n,(cfg,rows) in SETS.items():
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['','']+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}0102_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows])
