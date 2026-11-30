import pandas as pd,re,csv,sys,datetime as dt,itertools
sys.path.insert(0,'/home/claude/pinwork'); import pin
SRC='/mnt/user-data/attachments/37afa124-b3e7-54a9-b639-810e8e9668df/38c7dfde-productor-export.csv'
OUT='/home/claude/pins'; BASE='https://janjamin.github.io/pins/img/'
d=pd.read_csv(SRC); d=d[(d.Marketplace=='US')&d.Title.str.match(r'(?i)^i love')&(d.Color1!='black')]
d=d.sort_values(['Sold (All time)','ProductType'],ascending=[False,True])
SUF=r'\s+(Funny Humor Retro|First Name Matching Couple Outfit|Drink Cocktail Bar|Foodie Food Lover|Student Major Graduation)$'
d['art']=d.Title.str.replace(SUF,'',regex=True).str.strip()
d['student']=d.Title.str.contains('Student Major Graduation')
d=d.drop_duplicates('art')
DONE={'I Love My Marine','I Love R&B','I Love Spaghetti','I Love Earth','I Love My Charlotte'}
BLOCK={'Crossfit','Motown','Jell-O Shots','Spam','PowerPoint Slides','Chemex','Tupperware Collection','White New Balance Sneakers','Zara','Munchkin','Charger','Favorite Bitch','Sociology'}
C={}
def put(cat,s):
    for w in s.split('|'): C[w]=cat
put('music','Afrobeats|CDJ|Dub|Dubstep|Jumpstyle|LFO|Moshpit|Music|New Wave|Prog Rock|Rap|Uptempo|XLR|90s|Y2K|Tour')
put('food','A Little Snack|Apples|Bread Rolls|Cashews|Chips|Chives|Cold Pizza|Crepes|Enchiladas|Fried Chicken|Gas Station Snacks|Gourmet|Honey|Kartoffelsalat|Leberkäse|Mashed Potatoes|Nachos|Pistachios|Rice Pudding|Soy Sauce|Vegetables|Watermelon|Bratwurst|Camembert|Cheeseburger|Donut|Filet|Soul Food|Tapenade|Chin-chin')
put('drinks','Apple Cider|Craft Beer|Ginger Ale|Juice|Keg Stands|Lemon Iced Tea|Tap Water|Water|Moscow Mule|Home Bar')
put('fitness','Biceps|Glutes|Fencing|Running|Yoga Strap|Yoga Instructor|Outside Player')
put('animals','Cat|Donkey|Fila Brasileiro|Peacock|Yellow-bellied Slider Turtle|Honeybee')
PEOPLE={'Biker Husband':'biker wife','Carpenter':'carpenter wife and girlfriend','Firstborn':'proud moms and dads','Handyman':'handyman wife','Inventor':'inventors and makers','Judge':'judge family and law clerks','Knight':'medieval fans and LARP','Lineman':'lineman wife and girlfriend','Psychologist':'psychologist partner and patients','Soulmate':'couples and anniversaries','Tour Guide':'tour guide partners and travelers','Berry Picker':'berry farm and garden fans','Clients':'freelancers and agency life','Security':'security guards and IT security'}
for k in PEOPLE: C[k]='people'
NAMES='Aiden Angelique Annika Calliope Camille David Ellie Emiliano Ernesto Frances Franziska Igor Jose Kathryn Kevin Lars Leander Leif Leyla Logan Lorenzo Luc Luca Madison Magnus Marco Mario Mason Melissa Milo Natalia Nelly Palmer Pia Rosie Ryan Sarai Teodoro Theodor Tony Walter'.split()
def word(art): return re.sub(r'(?i)^i love (my )?','',art)
def cat(r):
    w=word(r.art)
    if r.student: return 'student'
    if w in NAMES: return 'names'
    return C.get(w,'funny')
d['w']=d.art.map(word); d['cat']=d.apply(cat,axis=1)
d=d[~d.art.isin(DONE)&~d.w.isin(BLOCK)]
BOARD={'music':'Music Lover T-Shirts','food':'Foodie T-Shirts','drinks':'Drinks & Cocktail T-Shirts','fitness':'Gym & Sport T-Shirts','animals':'Animal Lover T-Shirts','people':'Proud Family & Job T-Shirts','student':'Graduation Gift T-Shirts','names':'Name & Couple T-Shirts','funny':'Funny Graphic Tees'}
def texts(r):
    a,w,c=r.art,r.w,r.cat; q=f'"{a}"'
    if c=='music':
        t=f'{a} T-Shirt – Retro {w} Music Lover Gift'
        ds=f'Iconic retro {q} tee with a red heart for every {w} fan, DJ and music lover. Wear it to concerts, festivals, raves and record shopping. A fun Christmas or birthday gift for musicians and music nerds.'
        kw=f'{w.lower()} shirt, music lover gift, concert outfit, festival shirt, gift for musician'
    elif c=='food':
        t=f'{a} T-Shirt – Funny {w} Lover Foodie Gift'
        ds=f'Funny retro {q} tee for every {w.lower()} lover, foodie and home cook. Perfect for dinner parties, food festivals, family photos and lazy weekends. A cute Christmas or birthday gift for food lovers.'
        kw=f'{w.lower()} lover gift, foodie shirt, funny food shirt, gift for foodie, food lover tee'
    elif c=='drinks':
        t=f'{a} T-Shirt – Funny {w} Lover Party Shirt'
        ds=f'Retro {q} tee with a red heart for every {w.lower()} fan. Perfect for happy hour, bar nights, BBQs and bachelor or bachelorette parties. A funny Christmas or birthday gift for drink lovers and friends.'
        kw=f'{w.lower()} shirt, funny drinking shirt, party shirt, bar night outfit, gift for friend'
    elif c=='fitness':
        t=f'{a} T-Shirt – Funny {w} Lover Gym & Sport Gift'
        ds=f'Bold retro {q} tee for gym lovers, athletes and workout buddies. Wear it to training, races and game day. A funny Christmas or birthday gift for every {w.lower()} fan.'
        kw=f'{w.lower()} shirt, gym shirt, workout tee, fitness gift, athlete gift'
    elif c=='animals':
        t=f'{a} T-Shirt – Cute {w} Lover Gift'
        ds=f'Cute retro {q} tee with a red heart for every {w.lower()} lover and animal fan. Great for zoo days, farm visits and cozy weekends. A sweet Christmas or birthday gift for kids and adults.'
        kw=f'{w.lower()} lover gift, animal lover shirt, cute animal tee, pet lover gift, gift for kids'
    elif c=='people':
        t=f'{a} T-Shirt – Funny Gift for '+PEOPLE[w].title().replace(' And ',' & ')
        ds=f'Retro {q} tee with a red heart – a sweet gift for {PEOPLE[w]}. Show some love at work, family gatherings and celebrations. A funny Christmas, birthday or anniversary gift.'
        kw=f'{w.lower()} gift, i love my {w.lower()}, proud {w.lower()}, anniversary gift, christmas gift'
    elif c=='student':
        t=f'{a} T-Shirt – {w} Student & Graduation Gift'
        ds=f'Retro {q} tee for {w} students, majors and new graduates. Perfect for campus, study sessions and graduation parties. A fun gift for college students and future professionals.'
        kw=f'{w.lower()} student, {w.lower()} major, graduation gift, college shirt, class of 2027'
    elif c=='names':
        t=f'{a} T-Shirt – Matching Couple Name Shirt for {w}'
        ds=f'Retro {q} name tee – a sweet gift for the boyfriend, girlfriend, husband or bestie of {w}. Matching couple outfit for Christmas, Valentine\'s Day, anniversaries and family photos.'
        kw=f'{w.lower()} name shirt, matching couple shirts, i love my {w.lower()}, couple gift, valentines gift'
    else:
        t=f'{a} T-Shirt – Funny Retro {w} Graphic Tee'
        ds=f'Funny retro {q} tee with a bold red heart. A quirky conversation starter for work, parties and everyday wear – and a fun Christmas or birthday gift for everyone who loves {w.lower()}.'
        kw=f'{w.lower()} shirt, funny graphic tee, quirky gift, retro i love shirt, christmas gift idea'
    return t[:100],ds[:500],kw
if __name__=='__main__':
    # Mischen: Kategorien abwechselnd
    groups={k:list(g.itertuples()) for k,g in d.groupby('cat')}
    order=[]
    while any(groups.values()):
        for k in sorted(groups,key=lambda k:-len(groups[k])):
            if groups[k]: order.append(groups[k].pop(0))
    N=int(sys.argv[1]) if len(sys.argv)>1 else 98
    order=order[:N]
    slots=['13:00','16:00','19:00','22:00','00:30','02:00','03:30']
    start=dt.date(2026,10,31); rows=[]
    for i,r in enumerate(order):
        day=start+dt.timedelta(days=i//7); hh=slots[i%7]
        if hh<'05': day=day+dt.timedelta(days=1)
        slug=re.sub(r'[^a-z0-9]+','-',r.art.lower().replace('&','n').replace('ä','ae').replace('ö','oe').replace('ü','ue')).strip('-')
        pin.make(r.art,'w1' if i%2 else 'w2',f'{OUT}/img/{slug}.jpg')
        t,ds,kw=texts(r)
        rows.append([t,BASE+slug+'.jpg',BOARD[r.cat],'',ds,'https://www.amazon.com/dp/'+r.Asin,f'{day}T{hh}:00',kw])
    with open(f'{OUT}/batch_2026-10-31.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['Title','Media URL','Pinterest board','Thumbnail','Description','Link','Publish date','Keywords']); w.writerows(rows)
    print(len(rows), rows[0][6], rows[-1][6]); print(pd.Series([r[2] for r in rows]).value_counts().to_dict())
    print('Rest übrig:',len(d)-len(rows))
