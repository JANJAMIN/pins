import json, re, sys, shutil, os
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
# Kandidaten aus cand_1214.py (neue Woerter: Berufe/Handwerk, Wildtiere, Food, Damen/Beauty). Marken-/Risiko-Streichungen: Plankton (Zeichentrickfigur),
# Gophers (Team), Rioja (geschuetzte Herkunft), Gabber, Titmice, Payroll, Archiving, Clean Homes, Hair Stylists (Dublette Hairdressing)
G={
 ('Explore','Skilled Trades, Tradesman, Hard Worker',''):'Plumbing,Carpentry,Roofing,Masonry,Tiling,Drywall,Machining,CNC Machines,Auto Repair',
 ('Explore','Construction Crew, Operator, Job Site',''):'Heavy Equipment,Excavators,Forklifts,Cranes',
 ('Explore','Truck Driver, Road Life, Logistics Crew',''):'Trucking,Logistics,Dispatch',
 ('Explore','Outdoor Work, Green Thumb, Groundskeeper',''):'Landscaping,Lawn Care,Forestry,Surveying',
 ('Explore','Healthcare Hero, Medical Team, Clinic Life',''):'Dentistry,Pharmacy,Midwifery,Radiology,Med School',
 ('Explore','Pet Professional, Animal Care, Pet Lover',''):'Vet Techs,Dog Grooming,Pet Sitting',
 ('Explore','Teacher Life, Classroom, School Staff',''):'Daycare,Homeschooling,Kindergarten,Preschool',
 ('Explore','Game Day, Team Sports, Sideline',''):'Coaching,Refereeing,Umpiring,Lifeguarding',
 ('Explore','Math Nerd, Student, Classroom',''):'Algebra,Calculus',
 ('Explore','Law Student, Future Lawyer, Study Life',''):'Law School',
 ('Explore','Map Lover, Teacher, Travel Nerd',''):'Geography',
 ('Explore','Service Industry, Hospitality Crew, Hard Worker',''):'Bartending,Hospitality,Catering,Food Trucks,Line Cooks,Dishwashing,Housekeeping,Retail,Barbering',
 ('Explore','Office Life, Finance Team, Numbers Person',''):'Bookkeeping,Real Estate,Insurance,Banking',
 ('Explore','Helping Others, Care Team, Community',''):'Social Work,Counseling',
 ('Explore','Librarian, Bookworm, Museum Fan',''):'Library Work,Curating',
 ('Explore','Bird Watcher, Birding, Nature Fan',''):'Ospreys,Warblers,Doves',
 ('Explore','Wildlife Lover, Safari, Nature Fan',''):'Jackals,Gazelles,Antelopes,Ibex,Marmots,Prairie Dogs',
 ('Explore','Ocean Lover, Marine Life, Diver',''):'Hammerheads,Mantis Shrimp',
 ('Food','Scotland, Burns Night, Foodie',''):'Haggis',
 ('Food','Home Cooking, Comfort Food, Potluck',''):'Casseroles,Cranberry Sauce',
 ('Food','Japanese Food, Foodie, Lunch Break',''):'Bento,Soba',
 ('Food','Bakery, Deli, Sweet Tooth',''):'Kulfi,Sticky Buns,Rugelach,Knishes,Blintzes',
 ('Drinks','Coffee Lover, Morning Brew, Caffeine',''):'French Press',
 ('Drinks','Cocktail Hour, Bartender, Cheers',''):'Highballs',
 ('Music','Trad Session, Celtic, Folk Fan',''):'Irish Music',
 ('Music','Film Music, Soundtrack, Orchestra',''):'Movie Scores'}
DAM={'Hairdressing':'Hair Stylist, Salon Life, Beauty Pro','Lash Techs':'Beauty Pro, Salon Life, Lash Artist','Nail Techs':'Nail Artist, Salon Life, Beauty Pro',
 'Estheticians':'Skincare Pro, Spa Life, Beauty','Brow Artists':'Beauty Pro, Salon Life, Makeup','Vintage Fashion':'Retro Style, Thrift Finds, Fashion Lover',
 'Honeymoons':'Newlyweds, Just Married, Wife Life','Galentines':'Girls Night, Best Friends, Bestie','Fantasy Romance':'Book Lover, Bookish, Romance Reader',
 'Dark Academia':'Bookish, Aesthetic, Library','Clean Girl':'Aesthetic, Minimal Style, Self Care','Old Money Style':'Classic Fashion, Elegant, Aesthetic',
 'Sage Green':'Favorite Color, Aesthetic, Earthy','Butter Yellow':'Favorite Color, Pastel, Aesthetic','Cherry Red':'Favorite Color, Retro, Aesthetic',
 'Gold Hoops':'Jewelry Lover, Accessories, Style','Friendship Bracelets':'Best Friends, Concert Season, Crafty','Sunday Resets':'Self Care, Cozy Home, Routine',
 'Cleaning':'Clean Home, Mom Life, Tidy'}
MY=set()
it=[]
for (cl,kw,my),s in G.items():
    for w in s.split(','): it.append(dict(cluster=cl,shirt_text=('I Love My ' if my else 'I Love ')+w,kernwort=w,kw=kw))
itD=[dict(cluster='Damen',shirt_text=('I Love My ' if w in MY else 'I Love ')+w,kernwort=w,kw=k) for w,k in DAM.items()]
def title(a,k):
    t=a
    for ph in [p.strip().title() for p in k.split(',')]:
        if len(t+' '+ph)<=60: t=t+' '+ph
        else: break
    return t
seen=set()
def build(items):
    rows=[]
    for x in items:
        t0=' '+' '.join(toks(x['kernwort']))+' '
        if any((t0 in h or h in t0) and len(h.strip())>2 for h in H) or t0 in seen: print('DUP',x['kernwort']); continue
        seen.add(t0)
        k=x['kw']; t=title(x['shirt_text'],k); ws=re.findall(r'[a-z0-9]+',t.lower())
        dup=[w for w in set(ws) if ws.count(w)>1 and len(w)>2]
        if dup: k=', '.join(p for p in k.split(', ') if not set(re.findall(r'[a-z]+',p.lower()))&set(dup)); t=title(x['shirt_text'],k)
        ws=re.findall(r'[a-z0-9]+',t.lower()); assert not [w for w in set(ws) if ws.count(w)>1 and len(w)>2], t
        assert not re.search(r'gift|geschenk|cadeau|regalo|shirt|hoodie|\btee\b',t+k,re.I), t
        rows.append(x|{'kw':k,'title':t})
    return rows
A=build(it); D=build(itD)
out='/home/claude/pins/mba/run/2026-12-14/'; os.makedirs(out,exist_ok=True)
for n,rows,src in (('ilA',A,'2026-12-13/ilA_cfg.json'),('ilD',D,'2026-12-13/ilD_cfg.json')):
    open(out+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+['']*8+['']) for r in rows))
    shutil.copy('/home/claude/pins/mba/run/'+src,out+n+'_cfg.json'); json.dump(rows,open(f'/tmp/kt/il/{n}14_rows.json','w'))
    print(n,len(rows)); [print('  ',r['title'],len(r['title'])) for r in rows if len(r['title'])<32 or len(r['title'])>58]
