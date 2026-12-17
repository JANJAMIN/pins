# 17.12.: I Love - Fangnetz EN (neue Nischen: Handwerk/Hobbys, Wildtiere, Regional-Food, Drinks, Musik, Damen) + Gewinner (8) Kartenspiele in Landessprache
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2026-12-17/'; os.makedirs(OUT,exist_ok=True)
EN={
 'Outdoors, Explorer, Weekend Adventure':'Ice Sculpting,Hill Walking,Munro Bagging,Peak Bagging,Covered Bridges,Ghost Towns,Paragliding,Sailplanes,Tubing,Cliff Jumping,Wreck Diving,Polar Plunges,Dirt Roads,Back Roads,Scenic Routes,Night Skies',
 'Gardener, Green Thumb, Nature Lover':'Butterfly Gardens,Pollinator Gardens,Hydroponics,Microgreens,Rain Gardens,Moss,Lupines',
 'Countryside, Old Craft, Tradition':'Hedge Laying,Coppicing,Scything,Charcoal Making',
 'Wildlife, Animal Lover, Nature':'Binturongs,Pikas,Minks,Wolverines,Gnus,Tarsiers,Gibbons,Bonobos,Baboons,Dugongs,Cuttlefish,Tardigrades,Bullfrogs,Gila Monsters,Crocodiles,Kakapos',
 'Bird Watching, Birder, Nature Lover':'Grebes,Hoopoes,Swifts,Jackdaws,Rooks,Condors,Guinea Fowl',
 'Foodie, Comfort Food, Home Cooking':'Scrapple,Goetta,Spoonbread,Johnnycakes,Succotash,Fry Bread,Green Chile,Hatch Chiles,Boiled Peanuts,Maple Taffy,Tourtiere,Bannock',
 'British Food, Tea Time, Foodie':'Neeps And Tatties,Bubble And Squeak,Lardy Cake,Parkin,Eccles Cakes,Jellied Eels,Mushy Peas,Fairy Bread',
 'World Food, Foodie, Street Food':'Lokum,Simit,Menemen,Labneh,Zaatar,Mujaddara,Kibbeh,Fattoush,Injera,Fufu,Biltong,Bunny Chow,Peri Peri,Adobo,Char Siu,Xiaolongbao,Hotteok,Pad See Ew,Som Tam,Khao Soi,Mango Sticky Rice',
 'Drink Lover, Classic Drinks, Cheers':'Malted Milk,Ayran,Glogg,Pulque,Chicha',
}
DAM={'Cozy Girl, Self Care, Women':'Tablescaping,Grazing Tables,Slow Living,Hygge,Rainy Mornings'}
cl_of=lambda k:('Food' if 'Food' in k else 'Drinks' if 'Drink' in k else 'Music' if 'Music' in k else 'Explore')
enH=[(cl_of(k),'I Love '+w,k) for k,s in EN.items() for w in s.split(',')]+[('Damen','I Love '+w,k) for k,s in DAM.items() for w in s.split(',')]
rowsA=build(enH)
# dunkle Varianten fuer ausgewaehlte starke Nischen (Vintage-Look)
DK={'Ghost Towns','Night Skies','Back Roads','Dirt Roads','Wolverines','Crocodiles','Tardigrades','Gila Monsters','Condors','Jackdaws','Green Chile','Hatch Chiles','Biltong','Glogg','Hygge','Polar Plunges'}
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsA if r['kernwort'] in DK]
# Gewinner (8) Kartenspiele in Landessprache (Kann-nicht schon 15.12.; I Love Scopa/Briscola/Burraco/Tute/Mus bisher nur Altbestand ohne Sprachmarkt)
DEK=[('Skat','Kartenspiel, Skatabend, Kneipe'),('Doppelkopf','Kartenspiel, Spieleabend, Familie'),('Schafkopf','Kartenspiel, Bayern, Wirtshaus'),('Rommé','Kartenspiel, Spieleabend, Oma Opa')]
deD=[('default','I Love '+w,'Retro Stil, '+k) for w,k in DEK]
ITK=[('Scopa','Gioco Di Carte, Partita, Amici'),('Briscola','Gioco Di Carte, Bar, Nonno'),('Burraco','Gioco Di Carte, Torneo, Amiche')]
itH=[('default','I Love '+w,k) for w,k in ITK]; itD=[('default','I Love '+w,'Stile Retrò, '+k) for w,k in ITK]
ESK=[('Tute','Juego De Cartas, Partida, Abuelo'),('Mus','Juego De Cartas, Bar, Amigos')]
esH=[('default','I Love '+w,k) for w,k in ESK]; esD=[('default','I Love '+w,'Estilo Retro, '+k) for w,k in ESK]
SETS={'ilA':(base,rowsA),'ilAD':(dark(base),build(enD,new=False,tag='D')),'ilDED':(dark(de(base)),build(deD,new=False,tag='DED')),
      'ilIT':(itc(base),build(itH,new=False,tag='IT')),'ilITD':(dark(itc(base)),build(itD,new=False,tag='ITD')),
      'ilES':(esc(base),build(esH,new=False,tag='ES')),'ilESD':(dark(esc(base)),build(esD,new=False,tag='ESD'))}
os.makedirs('/tmp/kt/il',exist_ok=True)
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}17_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows][:4])
