# 15.12.: I Love - Gewinner-Ausbau (gewinner_2026-12-14 Punkte 1,3,5,6) + Fangnetz (Berufe/UK), hell + dunkel, DE-Partywoerter .de
import json, re, sys, os, copy
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
OUT='/home/claude/pins/mba/run/2026-12-15/'; os.makedirs(OUT,exist_ok=True)
base=json.load(open('/home/claude/pins/mba/run/2026-12-14/ilA_cfg.json')); baseD=json.load(open('/home/claude/pins/mba/run/2026-12-14/ilD_cfg.json'))
QC={p['product']:p for p in json.load(open('/tmp/kt/kit/quotes_config.json'))['products']}
def dark(c):
    c=copy.deepcopy(c); c['text_color']='#F4EFE6'
    c['products']=[dict(p,colors=QC[p['product']]['colors_dark'][:10]) for p in c['products'] if p['product'] in QC and p['product']!='Raglan' and QC[p['product']].get('colors_dark')]
    return c
def de(c):
    c=copy.deepcopy(c); c['markets']={'.de':'de'}; c['title_tpl']={'de':'{a}'}
    for p in c['products']: p['markets']=['.de']; p['price']={'default':p['price']['default']}
    c['text_tpl']={'de|default':['Retro {a} Design mit fetter Vintage-Schrift und rotem Herz. Lustiges Statement für Damen, Herren und alle, die {w} lieben.',
        'Ikonische Typo im klassischen I-Love-Stil. Passt zu {k} und jedem Tag mit guter Laune, ob Geburtstag, Feier oder Alltag.',
        '{a} - ikonisches Retro I Love Design mit rotem Herz und fetter Vintage-Schrift. Für alle, die {w} lieben und gern feiern.']}
    c['desc_pad']='Retro Vintage I Love Design mit rotem Herz.'; return c
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
seen=set()
def build(items,new=True,tag=''):
    rows=[]
    for cl,art,k in items:
        w=re.sub(r'^I Love (My )?','',art); t0=' '+' '.join(toks(w))+' '
        if new and any((t0 in h or h in t0) and len(h.strip())>2 for h in H): print('DUP',w); continue
        if (t0,art,tag) in seen: print('DUPDAY',w); continue
        seen.add((t0,art,tag))
        t=title(art,k); ws=list(set(re.findall(r'[a-z0-9]+',art.lower())))+re.findall(r'[a-z0-9]+',t[len(art):].lower())
        dup={x for x in ws if ws.count(x)>1 and len(x)>2}
        if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&dup); t=title(art,k)
        ws=list(set(re.findall(r'[a-z0-9]+',art.lower())))+re.findall(r'[a-z0-9]+',t[len(art):].lower()); assert not [x for x in set(ws) if ws.count(x)>1 and len(x)>2], t
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(dict(cluster=cl,shirt_text=art,kernwort=w,kw=k,title=t))
    return rows
# (1) I LOVE MY KIND (Stufe 3)
KIDS=[('Oldest Child','Firstborn, Big Sibling, Family Humor'),('Youngest Child','Baby Of The Family, Sibling Humor, Funny'),('Only Child','Spoiled, Family Humor, Funny Parents'),
 ('Favorite Child','Funny Parents, Sibling Rivalry, Family Humor'),('Bonus Child','Stepparent, Blended Family, Stepmom Stepdad'),('Baby Child','Mom Dad Humor, Family, Funny Parents')]
kidsH=[('default','I Love My '+w,k) for w,k in KIDS]+[('default','I Love Being Firstborn','x')][:0]
kidsD=[('default','I Love My '+w,'Vintage Style, '+k) for w,k in KIDS]
# (3) FUNNY HUMOR RETRO .com
HUM={'Truck Stop Food':'Road Trip, Trucker Humor, Funny Retro','Drive Thrus':'Fast Food Humor, Funny Retro, Snack Lover','Vending Machines':'Snack Lover, Funny Retro, Office Humor',
 'Trash TV':'Funny Retro, Couch Potato, Binge Watching','Rest Stops':'Road Trip, Funny Retro, Travel Humor','Late Night Diners':'Night Owl, Funny Retro, Comfort Food',
 'Cheap Motels':'Road Trip, Funny Retro, Travel Humor','Free Samples':'Grocery Store Humor, Funny Retro, Snack Lover','Coupons':'Bargain Hunter, Funny Retro, Couponing Mom',
 'Clearance Racks':'Bargain Hunter, Shopping Humor, Funny Retro','Infomercials':'Late Night TV, Funny Retro, Nostalgia','Daytime TV':'Couch Potato, Funny Retro, Nostalgia',
 'Mall Food Courts':'90s Nostalgia, Funny Retro, Snack Lover','Fair Food':'County Fair, Funny Retro, Carnival Snacks','Junk Food':'Snack Lover, Funny Retro, Cheat Day',
 'Buffets':'All You Can Eat, Funny Retro, Foodie Humor','Diner Food':'Comfort Food, Funny Retro, Classic Americana'}
humH=[('default','I Love '+w,k) for w,k in HUM.items()]
HD=['Truck Stop Food','Drive Thrus','Vending Machines','Trash TV','Junk Food','Late Night Diners']
humD=[('default','I Love '+w,'Vintage Style, '+HUM[w]) for w in HD]+[('default','I Love Reality TV','Vintage Style, Couch Potato, Funny Retro, Binge Watching'),('default','I Love Dollar Stores','Vintage Style, Bargain Hunter, Funny Retro, Shopping')]
# (5) DRINKS/SODA dunkel (helle Originale existieren)
DRK=[('Root Beer','Vintage Style, Soda Fountain, Float Lover, Classic'),('Cream Soda','Vintage Style, Soda Lover, Vanilla, Classic Drinks'),('Sweet Tea','Vintage Style, Southern Style, Porch Life, Summer'),
 ('Sarsaparilla','Vintage Style, Old West, Saloon, Classic Soda'),('Ginger Ale','Vintage Style, Soda Lover, Classic Drinks, Bubbly')]
drkD=[('Drinks','I Love '+w,k) for w,k in DRK]
# Fangnetz: Berufe/Handwerk/Medizin + UK
JOB={'Skilled Trades, Tradesman, Hard Worker':'Linemen,HVAC,Pipefitting,Ironworking,Boilermakers,Upholstery,Locksmithing,Watchmaking,Logging,Railroads,Oil Rigs,Tugboats',
 'Craft And Trade, Maker, Old School':'Tailoring,Butchery,Cheesemaking,Winemaking,Orchards,Lobstering',
 'Working Crew, Hard Worker, Shift Life':'Warehouse Work,Delivery Driving,Postal Work,Tow Trucks,School Buses',
 'Office Life, Legal Team, Coworker':'Court Reporting,Paralegals,Data Entry',
 'Creative Work, Artist, Designer':'Web Design,Graphic Design,Videography,Stagehands,Costume Design,Film Making,Animation,Voice Acting',
 'Writer, Word Nerd, Newsroom':'Journalism,Copywriting,Translation,Tutoring',
 'Healthcare Hero, Medical Team, Clinic Life':'Audiology,Optometry,Chiropractic,Dialysis,Hospice,Home Health,Caregiving',
 'Flight Crew, Travel Life, Aviation':'Flight Attendants'}
JOBD={'Labor And Delivery':'Nurse Life, Medical Team, Baby Catcher','NICU':'Nurse Life, Tiny Patients, Medical Team','Phlebotomy':'Lab Life, Medical Team, Clinic Life',
 'Sonography':'Ultrasound Tech, Medical Team, Clinic Life','Speech Pathology':'Speech Therapist, School Team, Therapy Life','Waitressing':'Service Industry, Hospitality, Hard Worker',
 'Nannying':'Childcare, Kid Lover, Caregiver','Babysitting':'Childcare, Kid Lover, Teen Job'}
UK={'Ploughmans Lunch':'British Food, Pub Classic, Foodie','Custard Creams':'British Biscuits, Tea Time, Snack Lover','Digestives':'British Biscuits, Tea Time, Dunking',
 'Cullen Skink':'Scottish Food, Comfort Food, Foodie','Pub Lunches':'British Pub, Sunday Lunch, Foodie','Village Fetes':'British Summer, Country Life, Community',
 'Allotments':'Grow Your Own, Gardener, Green Thumb','Seaside Towns':'British Coast, Summer Holiday, Beach Lover','Piers':'British Seaside, Summer Holiday, Beach Lover'}
fang=[('Explore','I Love '+w,k) for k,s in JOB.items() for w in s.split(',')]+[('Food' if w not in ('Village Fetes','Allotments','Seaside Towns','Piers') else 'Explore','I Love '+w.replace('Ploughmans','Ploughmans'),k) for w,k in UK.items()]
fangD=[('Damen','I Love '+w,k) for w,k in JOBD.items()]
# (6) DE-Partywoerter (.de), Kniffel/Halligalli = Marken -> gestrichen
DEW=[('Remmidemmi','Party, Feiern, Karneval'),('Rambazamba','Party, Feiern, Lustig'),('Tohuwabohu','Chaos, Lustig, Familie'),('Rabatz','Party, Lustig, Krawall'),
 ('Firlefanz','Lustig, Quatsch, Spaß'),('Schabernack','Lustig, Streiche, Spaß')]
deH=[('default','I Love '+w,k) for w,k in DEW]; deD=[('default','I Love '+w,'Retro Stil, '+k) for w,k in DEW]+[('default','I Love Balla Balla','Retro Stil, Party, Verrückt, Lustig')]
SETS={'ilA':(base,build(kidsH+humH+fang)),'ilAD':(dark(base),build(kidsD+humD+drkD,new=False,tag='D')),'ilD':(baseD,build(fangD)),
      'ilDE':(de(base),build(deH)),'ilDED':(dark(de(base)),build(deD,new=False,tag='D'))}
for n,(cfg,rows) in SETS.items():
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if n.startswith('ilDE') else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}15_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows if len(r['title'])<30])
