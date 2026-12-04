import json, re, sys
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
wdb=[l.split(' | ') for l in open('/tmp/kt/wdb.txt').read().splitlines()]
have={K.norm(re.sub(r'^i love (my )?','',x.lower())).rstrip('s') for r in wdb for x in r}
haveset=set(have)
def partial(w):
    n=K.norm(w.lower()).rstrip('s'); toks=n.split()
    # Teilphrase: ein vorhandener Eintrag ist Praefix oder gleich einer Teilphrase (>=2 Tokens) bzw. Kernwort ohne Zusatz
    for i in range(len(toks)):
        for j in range(i+1,len(toks)+1):
            sub=' '.join(toks[i:j]).rstrip('s')
            if sub in haveset and (j-i>=1 and len(sub)>4): return sub
    return None
C=json.load(open('/tmp/kt/il/cand.json'))
C2={'Pets':'Pomeranians,Papillons,Pointers,Irish Setters,English Setters,Brittany Spaniels,Springer Spaniels,Cocker Spaniels,Coonhounds,Plott Hounds,Catahoulas,Anatolian Shepherds,Tibetan Mastiffs,Chow Chows,Shar Peis,Xolos,Pulis,Komondors,Briards,Malinois,Dutch Shepherds,Entlebuchers,Airedales,Wheatens,Border Terriers,Norfolk Terriers,Norwich Terriers,Bedlingtons,Toy Fox Terriers,Brussels Griffons,Affenpinschers,Japanese Chins,Coton De Tulear,Lagotto Romagnolos,Spanish Water Dogs,Portuguese Water Dogs,Duck Tollers,Flat Coated Retrievers,Chesapeake Bay Retrievers,Boykin Spaniels,Norwegian Elkhounds,Keeshonds,Abyssinian Cats,Birman Cats,Burmese Cats,Tonkinese Cats,Norwegian Forest Cats,Siberian Cats,Devon Rex Cats,Cornish Rex Cats,Bombay Cats,Himalayan Cats,Manx Cats,Turkish Vans,Chartreux Cats',
'Explore':'Pangolins,Okapis,Tapirs,Aardvarks,Wombats,Platypuses,Lemurs,Orangutans,Gorillas,Snow Leopards,Lynx,Bobcats,Badgers,Beavers,Moose,Bison,Armadillos,Opossums,Raccoons,Chipmunks,Squirrels,Bats,Seahorses,Stingrays,Orcas,Dolphins,Sea Otters,Walruses,Pelicans,Herons,Storks,Kingfishers,Bluebirds,Chickadees,Wrens,Finches,Barn Owls,Snowy Owls,Toucans,Macaws,Weaving,Macrame,Needle Felting,Bookbinding,Linocut,Printmaking,Stained Glass,Mosaics,Jewelry Making,Pyrography,Wood Carving,Whittling,Bonsai,Terrariums,Aquascaping,Herbalism,Composting,Homesteading,Canning,Fermenting,Cheese Making,Home Brewing,Sailing,Windsurfing,Kitesurfing,Snorkeling,Scuba Diving,Free Diving,Ice Fishing,Trout Fishing,Orienteering,Trail Running,Mountain Biking,Gravel Biking,Bikepacking,Unicycling,Juggling,Magic Tricks,Improv,Theater,Debate Club,Model Rockets,Robotics,3D Printing,Retro Gaming,Pinball,Darts,Billiards,Bowling,Mini Golf,Disc Golf,Cornhole,Shuffleboard,Croquet,Badminton,Squash,Table Tennis,Water Polo,Lacrosse,Field Hockey,Rugby,Cricket,Softball',
'Food':'Pad Thai,Spring Rolls,Bao Buns,Gyoza,Tempura,Udon,Banh Mi,Laksa,Satay,Jollof Rice,Shakshuka,Croque Monsieur,Ratatouille,Quiche,Crepes,Schnitzel,Goulash,Borscht,Blini,Gyros,Souvlaki,Moussaka,Tabbouleh,Arepas,Pupusas,Ceviche,Elote,Pozole,Chilaquiles,Poutine,Butter Tarts,Scones,Crumpets,Shepherds Pie,Sticky Toffee Pudding,Pavlova,Lamingtons,Key Lime Pie,Pecan Pie,Pumpkin Pie,Peach Cobbler,Banana Bread,Cornbread,Hush Puppies,Jambalaya,Beignets,Cheesesteaks,Deep Dish Pizza,Chicken Wings,Meatloaf,Pot Roast,Chicken Pot Pie,Deviled Eggs,Potato Salad,Coleslaw',
'Damen':'Sound Baths,Breathwork,Meditation,Skincare,Self Care,Bubble Baths,Slow Mornings,Picnics,Farmers Markets,Flea Markets,Antiques,Vintage Shopping,Romance Novels,Poetry,Audiobooks,Sewing,Dressmaking',
'Music':'Trumpets,Oboes,Bassoons,Xylophones,Marimbas,Steel Drums,Pianos,A Cappella,Big Band,Swing Music,Folk Music,Country Music,Blues,Funk,Soul Music,Disco,Reggae,Ska,Punk Rock,Heavy Metal,Classical Music,Orchestra',
'Drinks':'Hibiscus Tea,Earl Grey,Green Tea,Herbal Tea,Turkish Coffee,Horchata,Smoothies,Chocolate Milk,Iced Lattes,Flat Whites,Cortados,Irish Coffee,Hot Toddies,Gin And Tonic,Whiskey Sours,Bourbon,Tequila,Mezcal,Sake,Craft Beer,Stouts',
'Fitness':'Calisthenics,Weightlifting,Powerlifting,Strongman,Stair Climbing,Rucking,Sprinting,Hurdles,Pole Vault,Shot Put,Javelin'}
res={}
for cl in C2:
    ws=C.get(cl,[])+[w.strip() for w in C2[cl].split(',')]
    ok=[];pt=[]
    for w in ws:
        n=K.norm(w.lower()).rstrip('s')
        if n in haveset: continue
        p=partial(w)
        if p: pt.append(f'{w}~{p}'); continue
        ok.append(w)
    res[cl]=ok; print(cl,len(ok),ok); print('   teil:',pt)
json.dump(res,open('/tmp/kt/il/cand_ok.json','w'))
