# 29.12.: I Love - Gewinner-Ausbau gewinner_2026-12-28 (3 Vornamen-Paar, 4 Apres-Ski/Wintersport, 6 Biceps FR/ES, 8 Rillettes FR/Friarielli IT dunkel, 9 Electro/Dance + DE-Partywoerter) + Fangnetz EN
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2026-12-29/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
def I(cl,ws,k,my=False): return [(cl,('I Love My ' if my else 'I Love ')+w.strip(),k) for w in ws.split(',') if w.strip()]
# --- Gewinner (3) Vornamen-Paar (ganzjaehrig, ohne Valentinstag-Woerter)
NEN='Jessica,Ashley,Amanda,Megan,Brittany,Lauren,Rachel,Nicole,Heather,Amber,Ryan,Tyler,Justin,Brandon,Kyle,Derek'
NDE='Katrin,Sandra,Melanie,Nadine,Stefanie,Tobias,Florian,Sebastian,Markus,Stefan'
NFR='Aurélie,Émilie,Céline,Mathieu,Nicolas,Romain'
NIT='Francesca,Chiara,Valentina,Alessandro,Matteo,Davide'
NES='Lucía,Marta,Cristina,Javier,Sergio,Álvaro'
# --- (4) Wintersport
WEN=I('Explore','Apres Ski','Ski Trip, Winter Season, Mountain Life')
WEN2=I('Explore','Skiing,Snowboarding,Sledding,Cross Country Skiing,Powder Days,Ski Lifts,Snowshoeing,Ice Skating,Ski Lodges','Winter Season, Mountain Life, Snow Days')
# --- (9) Electro/Dance
ELEN=I('Music','Hardstyle,Shuffle Dance,Melbourne Bounce,Schranz,Trance,Hardtechno,Gabber','Rave Life, Festival Season, Dance Music')
# --- Fangnetz EN
EN={'Food':{'Foodie, Comfort Food, Home Cooking':'Pierogi,Kolaches,Empanadas,Arepas,Pupusas,Tamales,Pozole,Birria,Elote,Tres Leches,Baklava,Falafel,Shawarma,Tabbouleh,Dolmas,Spanakopita,Moussaka,Croquetas,Pintxos,Bao Buns,Udon,Soba,Onigiri,Katsu,Bibimbap,Bulgogi,Banh Mi,Laksa,Rendang,Satay,Biryani,Samosas,Butter Chicken,Dal,Jollof Rice,Plantains,Jerk Chicken,Ackee,Butter Tarts,Nanaimo Bars,Tourtiere,Lobster Rolls,Clam Chowder,Crab Cakes,Etouffee,Po Boys,Burnt Ends,Pulled Pork,Deviled Eggs,Pimento Cheese,Banana Pudding,Peach Cobbler,Pecan Pie,Key Lime Pie,Sweet Potato Pie,Zucchini Bread,Sticky Buns,Apple Fritters,Bear Claws,Danishes,Pain Au Chocolat,Eclairs,Panna Cotta,Biscotti,Focaccia,Ciabatta,Scotch Eggs,Sausage Rolls,Pork Pies,Cornish Pasties,Yorkshire Puddings,Toad In The Hole,Bangers And Mash,Cottage Pie,Mushy Peas,Beans On Toast,Sticky Toffee Pudding,Bread And Butter Pudding,Trifle,Eton Mess,Victoria Sponge,Bakewell Tarts,Welsh Cakes,Bara Brith,Cullen Skink,Clootie Dumpling,Goulash,Schnitzel,Spaetzle,Pelmeni,Borscht,Blini,Khachapuri,Kebabs,Halva,Tahini,Shakshuka,Labneh,Manakish'},
 'Drinks':{'Drink Lover, Happy Hour, Cozy Drinks':'Horchata,Agua Fresca,Bubble Tea,Thai Tea,Cortados,Flat Whites,Mochas,Hot Cocoa,Mulled Cider,Apple Cider,Lemonade,Cream Soda,Sarsaparilla,Ginger Beer,Mocktails,Palomas,Mojitos,Old Fashioneds,Manhattans,Martinis,Bloody Marys,Mimosas,Bellinis,Pinot Noir,Merlot,Chardonnay,Riesling,Malbec,Zinfandel,Soju,Mezcal,Rye Whiskey,Rum,Hard Cider,Sours,Shandy,Radlers'},
 'Music':{'Music Lover, Vinyl Nerd, Dance':'Bluegrass,Zydeco,Cajun Music,Tejano,Mariachi,Norteno,Cumbia,Merengue,Bossa Nova,Samba,Fado,Klezmer,Polka,Celtic Music,Sea Shanties,Barbershop,Doo Wop,Big Band,Swing Music,Bebop,Smooth Jazz,Jazz Fusion,Delta Blues,Grunge,Emo,Pop Punk,Ska,Post Punk,New Wave,Synthpop,Shoegaze,Indie Rock,Garage Rock,Doom Metal,Boom Bap,Drum And Bass,Dubstep,Jungle Music,House Music,Deep House,Minimal Techno,Ambient Music,Downtempo,Trip Hop'},
 'Explore':{'Hobby Lover, Maker, Weekend Fun':'Bonsai,Terrariums,Origami,Calligraphy,Hand Lettering,Bookbinding,Letterpress,Linocut,Screen Printing,Watercolor,Gouache,Oil Painting,Plein Air,Urban Sketching,Raku,Glassblowing,Stained Glass,Mosaics,Woodturning,Woodcarving,Whittling,Chainsaw Carving,Blacksmithing,Leatherwork,Macrame,Weaving,Embroidery,Cross Stitch,Needlepoint,Soap Making,Candle Making,Model Rockets,Model Trains,RC Cars,Ham Radio,Metal Detecting,Fossil Hunting,Rockhounding,Beachcombing,Sea Glass,Shell Collecting,Astrophotography,Storm Chasing,Cloud Watching,Kite Flying,Disc Golf,Ultimate Frisbee,Cornhole,Horseshoes,Croquet,Archery,Axe Throwing,Kayaking,Canoeing,Paddleboarding,Sailing,Fly Fishing,Ice Fishing,Bass Fishing,Crabbing,Trail Running,Ultrarunning,Triathlons,Gravel Biking,Mountain Biking,Unicycling,Roller Skating,Inline Skating'}}
PETS='Border Terriers,Jack Russells,Rat Terriers,Bull Terriers,Staffies,Corgis,Dachshunds,Frenchies,Pugs,Chihuahuas,Yorkies,Shih Tzus,Poodles,German Shepherds,Border Collies,Blue Heelers,Catahoulas,Plott Hounds,Bluetick Coonhounds,Black Mouth Curs,Anatolian Shepherds,Komondors,Pulis,Briards,Belgian Malinois,Dutch Shepherds,Cane Corsos,Shar Peis,Chow Chows,Basenjis,Pharaoh Hounds,Italian Greyhounds,Lhasa Apsos,Tibetan Terriers,Pekingese,Japanese Chins,Brussels Griffons,Affenpinschers,Miniature Pinschers,Schipperkes,Norwegian Elkhounds,Icelandic Sheepdogs,Swedish Vallhunds,Lagottos,Spinones,Pointers,English Setters,Irish Setters,Gordon Setters,Springer Spaniels,Cocker Spaniels,Clumber Spaniels,Duck Tollers,Flat Coated Retrievers,Chesapeake Bay Retrievers,Portuguese Water Dogs,Coton De Tulears,Sphynx Cats,Scottish Folds,British Shorthairs,Persian Cats,Norwegian Forest Cats,Siberian Cats,Birmans,Burmese Cats,Tonkinese Cats,Devon Rex Cats,Savannah Cats,Bombay Cats,Chartreux Cats,Turkish Vans,Manx Cats,Himalayan Cats,Tortie Cats,Grey Cats,Polydactyl Cats,Guinea Pigs,Hamsters,Gerbils,Ferrets,Chinchillas,Hedgehogs,Sugar Gliders,Pet Rats,Lop Rabbits,Bearded Dragons,Leopard Geckos,Crested Geckos,Ball Pythons,Corn Snakes,Tortoises,Axolotls,Budgies,Cockatiels,Lovebirds,Conures,African Greys,Cockatoos,Macaws,Canaries,Backyard Chickens,Pet Ducks,Pygmy Goats,Mini Donkeys,Alpacas,Mini Pigs,Highland Cows'
DAM={'Self Care, Cozy Girl, Women':'Chai Lattes,Oat Milk Lattes,Bookstores,Romance Novels,Cozy Mysteries,Journaling,Bullet Journals,Vision Boards,Scrapbooking,Pressed Flowers,Flower Arranging,Peonies,Tulips,Sunflowers,Dahlias,Hydrangeas,Lavender Fields,Wildflowers,Cottagecore,Pink Bows,Thrifting,Nail Art,Pedicures,Wall Pilates,Mat Pilates,Walking Pads,Sound Baths,Breathwork,Tea Parties,Garden Parties'}
DROPW={'Archery','Axe Throwing','Shawarma','Kebabs','Rum','Ball Pythons'}  # Waffen-Naehe/Mehrdeutig/zu generisch
enH=[(cl,'I Love '+w,k) for cl,d in EN.items() for k,s in d.items() for w in s.split(',') if w not in DROPW]
enH+=[('Damen','I Love '+w,k) for k,s in DAM.items() for w in s.split(',')]+[('Pets','I Love My '+w,'Pet Lover, Rescue, Animal Lover') for w in PETS.split(',')]
NAMES_EN=I('default',NEN,'Boyfriend Girlfriend, Husband Wife, Couple Matching',my=True)
rowsW=build(NAMES_EN+WEN2+ELEN)          # Gewinner EN mit Dubletten-Check
rowsWA=build(WEN,new=False)                 # Apres Ski EN (Original nur .de)
rowsF=build(enH)
MAXF=int(os.environ.get('MAXF','999'))
rowsA=rowsW+rowsWA+rowsF[:MAXF]
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsWA+[x for x in rowsW if x['kernwort'] in ('Hardstyle','Schranz','Hardtechno','Snowboarding','Skiing')]]
# DE
deH=I('default',NDE,'Freund Freundin, Ehemann Ehefrau, Partnerlook',my=True)+I('default','Skifahren,Rodeln,Langlauf,Snowboarden,Schlittschuhlaufen','Winterurlaub, Berge, Schnee')+I('default','Tamtam,Trubel,Übermut','Party, Feiern, Gute Laune')+I('default','Hardstyle,Schranz,Hardtechno','Rave, Festival, Tanzen')
rowsDE=build(deH,tag='DE')
deD=[('default','I Love Après-Ski','Retro Stil, Winterurlaub, Skihütte, Berge')]+[('default',r['shirt_text'],'Retro Stil, '+r['kw']) for r in rowsDE if r['kernwort'] in ('Tamtam','Trubel','Übermut','Rodeln','Skifahren')]
# FR / IT / ES
frH=I('default',NFR,'Copain Copine, Mari Femme, Couple Assorti',my=True)+[('default','I Love Après-Ski','Ski, Vacances À La Montagne, Station'),('default','I Love Biceps','Humour Femme, Salle De Sport, Musculation')]
itH=I('default',NIT,'Fidanzato Fidanzata, Marito Moglie, Coppia',my=True)+[('default','I Love Après-Ski','Sci, Montagna, Settimana Bianca')]
esH=I('default',NES,'Novio Novia, Marido Esposa, Pareja',my=True)+[('default','I Love Après-Ski','Esquí, Montaña, Nieve'),('default','I Love Biceps','Humor Mujer, Gimnasio, Musculación')]
SETS={'ilA':(base,rowsA),'ilAD':(dark(base),build(enD,new=False,tag='D')),
      'ilDE':(de(base),rowsDE),'ilDED':(dark(de(base)),build(deD,new=False,tag='DED')),
      'ilFR':(frc(base),build(frH,new=False,tag='FR')),'ilFRD':(dark(frc(base)),build([('default','I Love Rillettes','Style Rétro, Gourmand, Apéro, Terroir'),('default','I Love Après-Ski','Style Rétro, Ski, Montagne, Station')],new=False,tag='FRD')),
      'ilIT':(itc(base),build(itH,new=False,tag='IT')),'ilITD':(dark(itc(base)),build([('default','I Love Friarielli','Stile Retrò, Cucina Napoletana, Buongustaio')],new=False,tag='ITD')),
      'ilES':(esc(base),build(esH,new=False,tag='ES'))}
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}29_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows][:4])
from collections import Counter; print('Fangnetz frei',len(rowsF),Counter(r['cluster'] for r in rowsF)); print('Gewinner EN',[r['kernwort'] for r in rowsW+rowsWA])
