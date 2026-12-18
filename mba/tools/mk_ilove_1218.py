# 18.12.: I Love - Fangnetz EN (neue Nischen: Handwerk/Berufe, Volksfest/Motorsport, Regionalkueche US/Karibik/Skandinavien, Wildtiere/Voegel, Damen, Drinks, Musik) + DE Fangnetz (Hausmannskost, Feierabend)
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2026-12-18/'; os.makedirs(OUT,exist_ok=True)
EN={
 'Skilled Trades, Hard Worker, Crew Life':'Lumberjacking,Tool And Die,Tile Setting,Paving,Asphalt,Excavating,Sausage Making',
 'Trucker Life, Road Warrior, Hard Worker':'Long Haul,Flatbedding,Third Shift,Snow Plowing',
 'Wildland Crew, Outdoor Hero, Proud Crew':'Game Wardens,Wildland Fire,Smokejumpers',
 'Medical Team, Hospital Life, Healthcare':'Cardiology,Neurology,Surgical Tech,Anesthesia,Dietetics',
 'Teacher Life, School Staff, Funny Teacher':'Special Education,Lunch Duty,Recess',
 'Sports Fan, Game Day, Proud Crew':'Scorekeeping,Groundskeeping,Greenskeeping',
 'Funny Mom, Home Life, Chores Humor':'Laundry Day,Ironing,Batch Cooking',
 'County Fair, Small Town, Weekend Fun':'Hay Rides,Monster Trucks,Demolition Derby,Drag Racing,Slot Cars,Snowmobiles,Pontoon Boats,Fat Biking,Whitewater',
 'Dance Lover, Retro Dance, Party':'Contra Dancing,Waltzing',
 'Sports Fan, Winter Sports, Athlete':'Biathlon','Majorette, Parade, Halftime Show':'Baton Twirling','Classical Music, Stage Lover, Theater Fan':'Operetta,Organ Music',
 'Midwest Food, Comfort Food, Foodie':'Bierocks,Lefse,Lutefisk,Krumkake,Kringle,Booyah,Hotdish,Burgoo,Coney Dogs',
 'Southern Food, Comfort Food, Foodie':'Cracklins,Shrimp Boils','Hawaiian Food, Island Life, Foodie':'Malasadas,Loco Moco,Shave Ice','Summer Treats, Fair Food, Foodie':'Snow Cones',
 'Latin Food, Foodie, Street Food':'Menudo,Conchas,Tostones,Cubanos','Caribbean Food, Island Life, Foodie':'Roti,Ackee,Cou Cou,Callaloo',
 'Wildlife, Animal Lover, Nature':'Bilbies,Kinkajous,Coatis,Fennecs,Markhors,Muskrats,Garter Snakes,Jumping Spiders,Nautiluses',
 'Bird Watching, Birder, Nature Lover':'Kookaburras,Lyrebirds,Galahs,Lorikeets,Hornbills,Takahes,Keas,Ptarmigans,Thrushes,Sapsuckers',
 'Drink Lover, Classic Drinks, Cheers':'Malts,Phosphates,Perry,Baijiu,Cachaca,Raki',
 'Music Lover, Vinyl Nerd, Dance':'Rocksteady,Soukous',
}
DAM={'Beauty Lover, Self Care, Women':'Press On Nails,Brow Lamination,Box Braids','Plant Mom, Plant Lady, Green Thumb':'Monstera,Pothos,African Violets,Ikebana','Cozy Girl, Vintage Vibes, Women':'Grandmacore'}
cl_of=lambda k:('Food' if 'Food' in k or 'Treats' in k else 'Drinks' if 'Drink' in k else 'Music' if ('Music' in k and 'Classical' not in k) else 'Explore')
enH=[(cl_of(k),'I Love '+w,k) for k,s in EN.items() for w in s.split(',')]+[('Damen','I Love '+w,k) for k,s in DAM.items() for w in s.split(',')]
rowsA=build(enH)
DK={'Long Haul','Third Shift','Wildland Fire','Smokejumpers','Monster Trucks','Demolition Derby','Drag Racing','Snowmobiles','Coney Dogs','Cracklins','Garter Snakes','Jumping Spiders','Baijiu','Raki','Rocksteady','Grandmacore'}
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsA if r['kernwort'] in DK]
DEW=[('Grünkohl','Kohlfahrt, Norddeutsch, Winteressen'),('Maultaschen','Schwäbisch, Hausmannskost, Feinschmecker'),('Leberkäse','Bayerisch, Brotzeit, Feinschmecker'),
     ('Kaiserschmarrn','Süßspeise, Hütte, Skiurlaub'),('Zwiebelkuchen','Herbst, Federweißer, Weinfest'),('Rouladen','Sonntagsessen, Hausmannskost, Oma Kocht'),
     ('Königsberger Klopse','Hausmannskost, Oma Kocht, Feinschmecker'),('Feierabendbier','Feierabend, Kollegen, Kumpel'),('Schrebergarten','Kleingärtner, Gärtnern, Laube'),('Wandertag','Wandern, Ausflug, Natur')]
deH=[('default','I Love '+w,k) for w,k in DEW]
deD=[('default','I Love '+w,'Retro Stil, '+k) for w,k in DEW if w in ('Feierabendbier','Schrebergarten','Grünkohl')]
SETS={'ilA':(base,rowsA),'ilAD':(dark(base),build(enD,new=False,tag='D')),'ilDE':(de(base),build(deH,tag='DE')),'ilDED':(dark(de(base)),build(deD,new=False,tag='DED'))}
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}18_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows][:4])
