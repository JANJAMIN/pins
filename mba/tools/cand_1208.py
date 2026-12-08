import re, sys
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
def toks(s): return [t.rstrip('s') for t in K.norm(re.sub(r'^i love (my )?','',s.lower())).split() if t not in ('cat','cats','dog','dogs')]
H={' '+' '.join(toks(x))+' ' for r in wdb for x in r[1:]}
C={
'dog':'Boykin Spaniels,Lagotto Romagnolos,Cesky Terriers,Lancashire Heelers,Norwegian Lundehunds,Pumis,Kooikerhondjes,Spinone Italianos,Bergamascos,Otterhounds,Harriers,Plott Hounds,Treeing Walkers,Catahoulas,Mountain Feists,Jindos,Shikokus,Kishus,Thai Ridgebacks,Swedish Vallhunds,Finnish Lapphunds,Icelandic Sheepdogs,Pyrenean Shepherds,Briards,Beaucerons,Entlebuchers,Appenzellers,Kromfohrlanders,Eurasiers,Tornjaks,Chinooks,Leonbergers,Kuvaszok,Komondors,Barbets,Wirehaired Vizslas,Pudelpointers,Drevers,Bluetick Coonhounds,Redbone Coonhounds',
'cat':'Chartreux Cats,Korat Cats,Havana Brown Cats,Nebelung Cats,Tonkinese Cats,Ocicats,Toygers,Lykoi Cats,Selkirk Rex Cats,Cornish Rex Cats,Devon Rex Cats,Peterbald Cats,Burmilla Cats,Somali Cats,Chausie Cats',
'explore':'Tide Pools,Mudlarking,Fossil Hunting,Rock Pools,Geocaching,Orienteering,Foraging,Wild Swimming,Fly Tying,Bonsai Trees,Moss,Ferns,Puffins,Badgers,Hedgehogs,Axolotls,Capybaras,Manatees,Narwhals,Pangolins,Okapis,Tapirs,Wombats,Platypuses,Lemurs,Red Pandas,Fennec Foxes,Snow Leopards,Barn Owls,Kestrels,Hummingbirds,Woodpeckers,Herons,Seahorses,Jellyfish,Octopuses,Sea Turtles,Coral Reefs,Northern Lights,Thunderstorms,Rainy Days,Foggy Mornings,Sunrises,Meteor Showers,Lighthouses,Waterfalls,Volcanoes,Mountain Lakes,Wildflowers,Tadpoles,Salamanders,Toads,Moths,Dragonflies,Snails,Crabs,Starfish,Sand Dollars,Seashells',
'damen':'Crochet,Knitting,Embroidery,Quilting,Pottery,Candle Making,Scrapbooking,Calligraphy,Afternoon Tea,Watercolor Painting,Pressed Flowers,Thrifting,Sewing,Cross Stitch,Macrame,Flower Arranging,Journaling,Tea Parties,Sunflowers,Peonies,Tulips,Lavender Fields',
'food':'Dumplings,Ramen,Pho,Bao Buns,Empanadas,Pierogi,Gnocchi,Risotto,Focaccia,Croissants,Cinnamon Rolls,Scones,Crumpets,Waffles,Bagels,Pretzels,Nachos,Tamales,Kimchi,Miso Soup,Gyoza,Mochi,Churros,Shakshuka,Falafel,Hummus,Paella,Lasagna,Pot Pies,Clam Chowder',
'music':'Banjos,Ukuleles,Cellos,Harps,Accordions,Mandolins,Bagpipes,Oboes,Bassoons,French Horns,Tubas,Trombones,Vinyl Records,Cassette Tapes,Choir,Bluegrass,Polka,Sea Shanties,Marching Band,Handbells',
'drinks':'Chai,Hot Cocoa,Kombucha,Lemonade,Root Beer,Apple Cider,Mulled Wine,Eggnog,Oolong Tea,Horchata,Matcha,Earl Grey,Turkish Coffee,Cold Brew'}
ok={}
for k,v in C.items():
    ok[k]=[]
    for w in v.split(','):
        t0=' '+' '.join(toks(w))+' '
        hit=[h for h in H if (t0 in h or h in t0) and len(h.strip())>2]
        if hit: continue
        ok[k].append(w)
    print(k,len(ok[k]),ok[k])
