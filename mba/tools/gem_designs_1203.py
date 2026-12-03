import json
M={'schlager':('top_schlager_vintage.jpg','Schlager','sparkling retro disco ball with gold and blue mirror tiles and stars','Schlager fans, party people, dancers and music lovers','Schlager party, disco, dancing','Schlager Disco Ball Vintage Retro Party Music Dancing','Party Mode'),
 'spaghetti':('top_spaghetti_vintage.jpg','Spaghetti','fork twirling a big bite of spaghetti with tomato sauce','pasta lovers, foodies, home cooks and Italian food fans','pasta, spaghetti, Italian food','Spaghetti Fork Vintage Retro Pasta Foodie Italian Food','Pasta Lover'),
 'running':('top_running_vintage.jpg','Running','pair of retro running sneakers in motion with speed lines','runners, joggers, marathon and run club members','running, jogging, marathon','Retro Running Sneakers Vintage Runner Jogger Marathon','Run Club'),
 'birdwatching':('top_birdwatching_vintage.jpg','Bird Watching','robin sitting on a pair of vintage binoculars','bird watchers, birders, nature lovers and hikers','bird watching, birder, robin','Robin On Binoculars Vintage Bird Watching Birder Nature','Birder')}
D=[]
for k,(src,word,mot,aud,look,t4,w2) in M.items():
    base=dict(src=src)
    def mk(lay,shade,title,b1,wd=''):
        b2='Retro vintage illustration with halftone texture and warm colors'+(', on a clean sticker outline' if shade=='D' else '')+'. For women, men, kids and families, birthdays and holidays.'
        pre=(f'I love {word.lower()}. ' if lay==1 else (f'{wd}. ' if lay==2 else ''))
        desc=pre+f'{mot[0].upper()+mot[1:]}. A retro vintage illustration for {aud}, with a classic look for {look} and everyday style.'
        assert len(title)<=60 and len(desc)>=75,(title,len(title))
        D.append(dict(id=f'GEM {k} vintage L{lay} {shade}',src=src,layout=lay,word=wd,shade=shade,title=title,b1=b1,b2=b2,desc=desc))
    b1=f'{mot[0].upper()+mot[1:]} in a retro vintage style. Cool design for {aud}.'
    mk(1,'H',('I Love '+word+' '+t4.split(' Vintage ')[0]+' Vintage Retro')[:60].rsplit(' ',0)[0],f'I love {word.lower()} with a red heart above a {mot}. Cool design for {aud}.',word)
    mk(4,'H',t4,b1); mk(4,'D',t4,b1)
    mk(2,'H',(w2+' '+t4)[:60].rsplit(' ',1)[0] if len(w2+' '+t4)>60 else w2+' '+t4,f'{w2} - '+b1,w2); mk(2,'D',D[-1]['title'],f'{w2} - '+b1,w2)
for d in D: print(d['id'],'|',d['title'],len(d['title']))
json.dump(D,open('/tmp/kt/gem/designs.json','w'),ensure_ascii=False)
