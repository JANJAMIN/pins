# 19.12.: I Love - Fangnetz EN (breite Kandidatenliste, Teilphrasen-Check filtert) + DE/FR/IT/ES Fangnetz (Landesspezialitaeten, Hobbys), hell + einige dunkel
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2026-12-19/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
EN={
 'Skilled Trades, Hard Worker, Crew Life':'Millwrighting,Pipefitting,Boilermaking,Ironworking,Sheet Metal,Glazing,Drywall,Scaffolding,Crane Operating,Locksmithing,Upholstery,Saddlery,Farriery,Coopering,Wheelwrighting,Glassblowing,Bookbinding,Letterpress,Sign Painting,Gilding,Clockmaking,Watchmaking,Shoemaking,Tailoring,Millinery,Taxidermy,Butchery,Cheesemaking',
 'Medical Team, Hospital Life, Healthcare':'Radiology,Pediatrics,Dermatology,Orthopedics,Phlebotomy,Respiratory Therapy,Sonography,Pathology,Midwifery,Triage,Paramedics,Audiology,Optometry,Podiatry,Occupational Therapy,Speech Therapy',
 'Office Life, Work Humor, Coworker':'Logistics,Procurement,Auditing,Bookkeeping,Underwriting,Actuarial Science,Grant Writing,Copywriting,Proofreading,Court Reporting,Notary Work,Recruiting,Data Entry',
 'Teacher Life, School Staff, Funny Teacher':'Phonics,Algebra,Geometry,Calculus,Chemistry,Biology,Physics,Spelling Bees,Science Fairs,Field Trips,Homeschooling,Substitute Teaching,Story Time',
 'Farm Life, Country Living, Rural':'Goat Farming,Sheep Shearing,Hay Season,Calving Season,Lambing,Tractor Pulls,Barn Dances,Corn Mazes,Orchards,Apple Picking,Maple Syrup,Sugaring,Chicken Keeping,Duck Keeping,Alpaca Farming,Dairy Farming',
 'Wildlife, Animal Lover, Nature':'Aardvarks,Pangolins,Okapis,Tapirs,Wombats,Quokkas,Numbats,Echidnas,Platypuses,Capybaras,Axolotls,Manatees,Narwhals,Belugas,Walruses,Puffins,Otters,Red Pandas,Snow Leopards,Lemurs,Sloths,Armadillos,Hedgehogs,Porcupines,Raccoons,Opossums,Skunks,Moose,Yaks,Llamas,Camels,Meerkats,Hyenas,Warthogs,Giraffes,Zebras,Hippos,Rhinos,Seahorses,Octopuses,Jellyfish,Starfish,Sea Turtles,Hermit Crabs,Lobsters,Snails,Frogs,Toads,Newts,Salamanders,Geckos,Chameleons,Iguanas,Tortoises,Ball Pythons,Tarantulas,Moths,Fireflies,Dragonflies,Ladybugs,Bumblebees,Beetles,Mantises',
 'Bird Watching, Birder, Nature Lover':'Herons,Egrets,Storks,Flamingos,Toucans,Macaws,Cockatoos,Parakeets,Budgies,Cockatiels,Finches,Wrens,Bluebirds,Chickadees,Nuthatches,Warblers,Kestrels,Vultures,Hummingbirds,Woodpeckers,Grebes,Geese,Mallards,Quails,Pheasants,Grouse',
 'World Food, Foodie, Home Cooking':'Pierogi,Pelmeni,Blini,Borscht,Goulash,Paprikash,Spaetzle,Schnitzel,Sauerkraut,Haggis,Black Pudding,Pasties,Scotch Eggs,Crumpets,Welsh Cakes,Bara Brith,Soda Bread,Colcannon,Boxty,Poutine,Butter Tarts,Nanaimo Bars,Tourtiere,Bannock,Frybread,Pozole,Tamales,Elote,Churros,Arepas,Pupusas,Empanadas,Feijoada,Brigadeiros,Ceviche,Chimichurri,Asado,Jollof,Fufu,Suya,Bobotie,Biltong,Bunny Chow,Shakshuka,Falafel,Hummus,Baklava,Dolma,Pide,Khachapuri,Plov,Momos,Bao,Congee,Dim Sum,Hot Pot,Udon,Onigiri,Okonomiyaki,Takoyaki,Mochi,Bibimbap,Bulgogi,Pho,Banh Mi,Laksa,Rendang,Satay,Adobo,Lumpia,Pancit,Halo Halo,Biryani,Samosas,Dosa,Pakoras,Gulab Jamun,Pavlova,Lamingtons,Meat Pies',
 'Southern Food, Comfort Food, Foodie':'Grits,Gumbo,Jambalaya,Etouffee,Beignets,Po Boys,Crawfish,Cornbread,Brisket,Burnt Ends,Pulled Pork,Hot Chicken,Clam Chowder,Lobster Rolls,Whoopie Pies,Funnel Cake,Corn Dogs,Cheese Curds,Deviled Eggs,Pimento Cheese,Banana Pudding,Peach Cobbler,Pecan Pie,Key Lime Pie,Sweet Potato Pie,Chess Pie,Shoofly Pie,Green Chile,Sopapillas,Kolaches,Chicken Fried Steak,Cincinnati Chili',
 'Drink Lover, Classic Drinks, Cheers':'Horchata,Agua Fresca,Lassi,Kombucha,Kefir,Mead,Soju,Limoncello,Mulled Wine,Eggnog,Hot Toddies,Bubble Tea,Thai Iced Tea,Yerba Mate,Rooibos,Earl Grey,Chamomile,Hot Cocoa,Cortados,Cold Brew',
 'Music Lover, Vinyl Nerd, Dance':'Bluegrass,Zydeco,Polka,Mariachi,Cumbia,Merengue,Bossa Nova,Samba,Fado,Klezmer,Celtic Music,Sea Shanties,Barbershop,Doo Wop,Big Band,Bebop,Ska,Grime,Drum And Bass,Trance,House Music,Italo Disco,Synthwave,Shoegaze,Emo,Grunge,Yacht Rock,Honky Tonk',
 'Band Kid, Musician, Music Lover':'Ukulele,Banjo,Mandolin,Accordion,Harmonica,Bagpipes,Cello,Harp,Tuba,Trombone,Bassoon,Piccolo,Timpani,Theremin,Handbells',
 'Hobby Lover, Weekend Fun, Retro':'Metal Detecting,Mudlarking,Rockhounding,Fossil Hunting,Stargazing,Astrophotography,Ham Radio,Model Trains,Model Rockets,Kite Flying,Bonsai,Terrariums,Aquascaping,Candle Making,Soap Making,Pottery,Wheel Throwing,Macrame,Crochet,Knitting,Quilting,Embroidery,Cross Stitch,Needlepoint,Weaving,Felting,Calligraphy,Journaling,Scrapbooking,Origami,Woodturning,Whittling,Wood Carving,Leatherwork,Stained Glass,Mosaics,Jigsaw Puzzles,Crosswords,Chess,Backgammon,Mahjong,Bingo,Trivia Night,Board Games',
 'Sports Fan, Game Day, Athlete':'Bowling,Darts,Billiards,Shuffleboard,Cornhole,Horseshoes,Bocce,Croquet,Disc Golf,Racquetball,Squash,Badminton,Table Tennis,Fencing,Archery,Curling,Ice Fishing,Fly Fishing,Kayaking,Canoeing,Paddleboarding,Sailing,Rowing,Surfing,Snorkeling,Scuba Diving,Bouldering,Caving,Backpacking,Trail Running,Ultrarunning,Triathlons,Cyclocross,Gravel Riding,Unicycling,Roller Skating,Skateboarding,Snowboarding,Cross Country Skiing,Snowshoeing,Sledding,Horseback Riding,Dressage,Barrel Racing,Show Jumping,Mushing,Falconry',
}
EN.update({
 'Farm Animals, Homestead, Country Life':'Silkies,Orpingtons,Leghorns,Wyandottes,Brahmas,Bantams,Nigerian Dwarfs,Nubians,Boer Goats,Highland Cows,Herefords,Holsteins,Merinos,Kunekune,Pot Bellied Pigs,Pekins,Donkeys,Mules',
 'Pet Lover, Rescue, Animal Lover':'Lionheads,Holland Lops,Bettas,Goldfish,Koi,Guppies,Bearded Dragons,Leopard Geckos,Corn Snakes,Crested Geckos,Lovebirds,Conures,African Greys,Ferrets,Chinchillas,Hamsters,Gerbils,Guinea Pigs,Rats,Hedgies',
 'Horse Girl, Equestrian, Barn Life':'Appaloosas,Friesians,Quarter Horses,Arabians,Haflingers,Shetland Ponies,Fjords,Percherons,Morgans,Ponies,Draft Horses',
 'Plant Lover, Gardener, Green Thumb':'Succulents,Cacti,Ferns,Orchids,Hostas,Dahlias,Zinnias,Marigolds,Lilacs,Magnolias,Camellias,Begonias,Geraniums,Hellebores,Snowdrops,Bluebells,Daffodils,Crocuses,Irises,Lupines,Foxgloves,Clematis,Wisteria,Heirloom Tomatoes,Pumpkins,Zucchini,Rhubarb,Garlic,Hot Peppers',
 'Nature Lover, Outdoors, Explorer':'Thunderstorms,Fog,Snow Days,Autumn Leaves,Sunsets,Tide Pools,Waterfalls,Glaciers,Volcanoes,Deserts,Canyons,Prairies,Wetlands,Old Growth Forests,Lighthouses',
 'Science Nerd, Smart Humor, Geek':'Geology,Paleontology,Entomology,Botany,Astronomy,Meteorology,Oceanography,Archaeology,Linguistics,Philosophy,Statistics,Economics,Robotics,Coding,Electronics,Soldering,3D Printing,Pinball,Arcades,Vinyl Records,Cassettes,Typewriters,Fountain Pens,Film Cameras,Darkroom',
 'Car Guy, Garage Life, Retro':'Tractors,Vintage Tractors,Muscle Cars,Hot Rods,Lowriders,Classic Cars,Vintage Trucks,Camper Vans,Motorcycles,Dirt Bikes,Sidecars,Scooters,Steam Trains,Trams,Sailboats,Tugboats,Biplanes,Gliders,Hot Air Balloons,Helicopters',
 'Family Love, Proud Family, Funny Family':'My Twin,My Big Sister,My Little Sister,My Big Brother,My Little Brother,My Cousins,My Grandkids,My Nieces,My Nephews,My Boyfriend,My Girlfriend,My Fiance,My Bestie,My Squad,My In Laws,My Stepdad,My Stepmom,My Bonus Mom,My Bonus Dad',
})
EN.update({
 'Maker, Craft Lover, Handmade':'Chair Caning,Rug Hooking,Basket Weaving,Broom Making,Tatting,Lacemaking,Bobbin Lace,Smocking,Tapestry,Batik,Tie Dye,Screen Printing,Linocut,Block Printing,Etching,Engraving,Enameling,Silversmithing,Goldsmithing,Lapidary,Gem Cutting,Bead Making,Jewelry Making,Wire Wrapping,Resin Art,Pyrography,Marquetry,Scroll Saw,Chip Carving,Cabinetry,Furniture Making,Machining',
 'Hard Worker, Crew Life, Proud Worker':'Arborists,Surveying,Pest Control,Linework,Well Drilling,Masonry,Chimney Sweeping,Window Washing,Pool Cleaning,Landscaping,Lawn Care,Hardscaping,Air Traffic Control,Lifeguarding,Ski Patrol,Park Rangers,Forestry,Fisheries,Zookeeping,Vet Techs,Dog Grooming,Dog Training,Dog Walking,Pet Sitting,Barbering,Cosmetology,Esthetics,Florists,Line Cooks,Pastry Chefs,Sommeliers,Distilling,Winemaking,Cider Making,Mail Carriers,Bus Driving,Railroading,Flight Attendants,Deckhands,Commercial Fishing,Crabbing,Shrimping,Oystering,Lobstering',
})
DAM={'Beauty Lover, Self Care, Women':'Gua Sha,Facials,Lash Extensions,Nail Art,Hair Braiding,Perfume',
     'Book Lover, Reading Girl, Bookish':'Romance Novels,Fantasy Novels,Cozy Mysteries,Audiobooks',
     'Brunch Girl, Tea Party, Women':'High Tea,Brunch,Mimosas,Tea Parties,Thrifting,Vintage Shopping',
     'Flower Lover, Garden Girl, Women':'Flower Arranging,Pressed Flowers,Wildflowers,Peonies,Sunflowers,Tulips,Hydrangeas,Cottagecore',
     'Baking Girl, Sweet Tooth, Women':'Cake Decorating,Cupcakes,Macarons,Croissants'}
cl_of=lambda k:('Food' if 'Food' in k else 'Drinks' if 'Drink' in k else 'Music' if 'Music' in k else 'Explore')
enH=[(cl_of(k),'I Love '+w,k) for k,s in EN.items() for w in s.split(',')]+[('Damen','I Love '+w,k) for k,s in DAM.items() for w in s.split(',')]
DROPW={'Brahmas','Arabians','Morgans','Nubians','Nigerian Dwarfs'}
enH=[x for x in enH if x[1][7:] not in DROPW]
rowsA=build(enH)
DK={'Lowriders','Taxidermy','Helicopters','Biplanes','Railroading','Shrimping','Oystering','Deckhands','Well Drilling','Linework','Boilermaking','Millwrighting','Mushing','Old Growth Forests','Scooters','Engraving'}
enD=[(r['cluster'],r['shirt_text'],'Vintage Style, '+r['kw']) for r in rowsA if r['kernwort'] in DK]
DEW=[('Labskaus','Norddeutsch, Hausmannskost, Seemann'),('Rinderrouladen','Sonntagsessen, Hausmannskost, Oma Kocht'),('Kartoffelsalat','Grillfest, Hausmannskost, Familie'),
     ('Bratkartoffeln','Hausmannskost, Feinschmecker, Kneipe'),('Dampfnudeln','Süßspeise, Bayerisch, Oma Kocht'),('Flammkuchen','Weinfest, Elsass, Feinschmecker'),
     ('Currywurst','Imbiss, Pott, Feinschmecker'),('Schupfnudeln','Schwäbisch, Hausmannskost, Feinschmecker'),('Rote Grütze','Norddeutsch, Nachtisch, Sommer'),
     ('Spaziergänge','Natur, Sonntag, Frische Luft'),('Kegeln','Kegelclub, Verein, Kumpel'),('Skatabend','Kartenspiel, Kumpel, Stammtisch'),('Stammtisch','Kneipe, Kumpel, Verein'),
     ('Schützenfest','Verein, Dorf, Feiern'),('Dorffest','Dorf, Feiern, Sommer'),('Gartenarbeit','Garten, Hobby, Natur'),('Holzhacken','Kamin, Winter, Outdoor'),('Angeln','Angler, See, Natur')]
deH=[('default','I Love '+w,k) for w,k in DEW]
rowsDE=build(deH,tag='DE'); KD={r['kernwort'] for r in rowsDE}
deD=[('default',r['shirt_text'],'Retro Stil, '+r['kw']) for r in rowsDE][:4]
FRW=[('Raclette','fondue, montagne, hiver'),('Galettes','Bretagne, crêperie, gourmand'),('Cassoulet','Sud Ouest, cuisine, gourmand'),('Pétanque','boules, apéro, été'),
     ('Tartiflette','montagne, hiver, gourmand'),('Choucroute','Alsace, cuisine, gourmand'),('Randonnée','nature, montagne, plein air'),('Pêche','pêcheur, nature, rivière')]
ITW=[('Arancini','Sicilia, cucina, buongustaio'),('Tiramisù','dolci, cucina, buongustaio'),('Cannoli','Sicilia, dolci, pasticceria'),('Bocce','gioco, estate, amici'),
     ('Polenta','montagna, cucina, nonna'),('Piadina','Romagna, cucina, estate'),('Passeggiata','estate, paese, amici'),('Pesca','pescatore, mare, natura')]
ESW=[('Paella','Valencia, cocina, familia'),('Churros','chocolate, merienda, dulce'),('Croquetas','tapas, cocina, abuela'),('Petanca','juego, verano, amigos'),
     ('Senderismo','montaña, naturaleza, aire libre'),('Pesca','pescador, mar, naturaleza'),('Gazpacho','verano, Andalucía, cocina'),('Torrijas','dulces, abuela, cocina')]
mk=lambda L:[('default','I Love '+w,k) for w,k in L]
SETS={'ilA':(base,rowsA),'ilAD':(dark(base),build(enD,new=False,tag='D')),
      'ilDE':(de(base),rowsDE),'ilDED':(dark(de(base)),build(deD,new=False,tag='DED')),
      'ilFR':(frc(base),build(mk(FRW),tag='FR')),'ilIT':(itc(base),build(mk(ITW),tag='IT')),'ilES':(esc(base),build(mk(ESW),tag='ES'))}
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}19_rows.json','w'))
    print(n,len(rows),[r['title'] for r in rows][:6])
from collections import Counter; print(Counter(r['cluster'] for r in rowsA))
