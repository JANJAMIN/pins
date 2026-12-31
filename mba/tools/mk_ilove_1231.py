# 31.12.: (Vorrat vom 30.12.) nur dunkle Vornamen-Paar-Varianten, Gewinner gewinner_2026-12-28 (3); urspr. 30.12.: I Love - Gewinner gewinner_2026-12-28 (3) Vornamen-Paar weitere Namen je Markt + dunkle Varianten, (4) Wintersport Sprachfassungen; Fangnetz EN erschoepft
import json, re, sys, os, copy
sys.path.insert(0,'/home/claude/pins/mba/tools')
src=open('/home/claude/pins/mba/tools/mk_ilove_1216.py').read()
exec(src[:src.index('# EN Fangnetz')])
OUT='/home/claude/pins/mba/run/2026-12-31/'; os.makedirs(OUT,exist_ok=True); os.makedirs('/tmp/kt/il',exist_ok=True)
def I(cl,ws,k,my=False): return [(cl,('I Love My ' if my else 'I Love ')+w.strip(),k) for w in ws.split(',') if w.strip()]
# exakte Text-Dubletten (alle Sprachen) fuer Namen
TX={K.norm(x) for r in wdb for x in r[1:2]}
def nd(items): 
    out=[]
    for it in items:
        if K.norm(it[1]) in TX or K.norm(it[1]+' H') in TX or K.norm(it[1]+' D') in TX: print('NAMEDUP',it[1]); continue
        out.append(it)
    return out
NEN='Jennifer,Melissa,Stephanie,Kimberly,Michelle,Christina,Danielle,Kelly,Crystal,Tiffany,Lindsay,Courtney,Kayla,Samantha,Chelsea,Natalie,Erin,Gemma,Kirsty,Stacey,Joshua,Andrew,Matthew,Christopher,Jason,Kevin,Travis,Cody,Dustin,Jeremy,Aaron,Nathan,Zachary,Craig,Gareth'
NDE='Julia,Sabrina,Daniela,Simone,Kathrin,Carina,Janina,Christina,Jennifer,Daniel,Michael,Christian,Thomas,Andreas,Patrick,Dennis,Sven,Maximilian,Benjamin,Philipp'
NFR='Julie,Camille,Pauline,Sophie,Élodie,Caroline,Audrey,Sandrine,Stéphanie,Julien,Thomas,Kévin,Maxime,Antoine,Guillaume,Sébastien,Jérémy,Damien'
NIT='Giulia,Sara,Martina,Federica,Silvia,Elena,Alessia,Roberta,Andrea,Marco,Luca,Simone,Stefano,Francesco,Lorenzo,Fabio,Daniele,Roberto'
NES='María,Paula,Raquel,Patricia,Beatriz,Elena,Sara,Silvia,David,Pablo,Alejandro,Carlos,Jorge,Rubén,Adrián,Iván,Diego,Daniel'
nEN=nd(I('default',NEN,'Boyfriend Girlfriend, Husband Wife, Couple Matching',my=True))
nDE=nd(I('default',NDE,'Freund Freundin, Ehemann Ehefrau, Partnerlook',my=True))
nFR=nd(I('default',NFR,'Copain Copine, Mari Femme, Couple Assorti',my=True))
nIT=nd(I('default',NIT,'Fidanzato Fidanzata, Marito Moglie, Coppia',my=True))
nES=nd(I('default',NES,'Novio Novia, Marido Esposa, Pareja',my=True))
# dunkle Varianten: heutige + gestrige Namen (29.12. nur hell)
Y={'en':'Jessica,Ashley,Amanda,Megan,Brittany,Lauren,Rachel,Nicole,Heather,Ryan,Tyler,Justin,Brandon,Kyle,Derek','de':'Katrin,Sandra,Melanie,Nadine,Stefanie,Tobias,Florian,Markus,Stefan',
   'fr':'Aurélie,Émilie,Céline,Mathieu,Nicolas,Romain','it':'Francesca,Chiara,Valentina,Alessandro,Matteo,Davide','es':'Lucía,Marta,Cristina,Javier,Sergio,Álvaro'}
SUF={'Vintage Style, ':' D','Retro Stil, ':' DE D','Style Rétro, ':' FR D','Stile Retrò, ':' IT D','Estilo Retro, ':' ES D'}
NL={'Vintage Style, ':(NEN,Y['en'],'Boyfriend Girlfriend, Husband Wife, Couple Matching'),'Retro Stil, ':(NDE,Y['de'],'Freund Freundin, Ehemann Ehefrau, Partnerlook'),
    'Style Rétro, ':(NFR,Y['fr'],'Copain Copine, Mari Femme, Couple Assorti'),'Stile Retrò, ':(NIT,Y['it'],'Fidanzato Fidanzata, Marito Moglie, Coppia'),'Estilo Retro, ':(NES,Y['es'],'Novio Novia, Marido Esposa, Pareja')}
def dk(items,ylist,pre):
    a,y,k=NL[pre]; out=[]
    for c,w,_ in I('default',a+','+y,'',my=True):
        if K.norm(w+SUF[pre]) in TX: print('DARKDUP',w); continue
        out.append((c,w,pre+k))
    return out
# Wintersport (4): Sprachfassungen + DE
deW=nd(I('default','Eisstockschießen,Hüttenzauber,Pulverschnee,Skiurlaub','Winterurlaub, Berge, Schnee'))
frW=nd(I('default','Ski,Raquettes','Vacances À La Montagne, Neige, Station'))[:2]
itW=nd(I('default','Sci,Settimana Bianca','Montagna, Neve, Inverno'))
esW=nd(I('default','Esquí,Nieve','Montaña, Invierno, Pistas'))
SETS={'ilA':(base,build(nEN,new=False)),'ilAD':(dark(base),build(dk(nEN,Y['en'],'Vintage Style, '),new=False,tag='D')),
      'ilDE':(de(base),build(nDE+deW,new=False,tag='DE')),'ilDED':(dark(de(base)),build(dk(nDE,Y['de'],'Retro Stil, ')+[('default','I Love Après-Ski','Retro Stil, Winterurlaub, Skihütte')][:0],new=False,tag='DED')),
      'ilFR':(frc(base),build(nFR+frW,new=False,tag='FR')),'ilFRD':(dark(frc(base)),build(dk(nFR,Y['fr'],'Style Rétro, '),new=False,tag='FRD')),
      'ilIT':(itc(base),build(nIT+itW,new=False,tag='IT')),'ilITD':(dark(itc(base)),build(dk(nIT,Y['it'],'Stile Retrò, '),new=False,tag='ITD')),
      'ilES':(esc(base),build(nES+esW,new=False,tag='ES')),'ilESD':(dark(esc(base)),build(dk(nES,Y['es'],'Estilo Retro, '),new=False,tag='ESD'))}
tot=0
SETS={k:v for k,v in SETS.items() if k.endswith('D')}
for n,(cfg,rows) in SETS.items():
    lang=n not in ('ilA','ilAD')
    open(OUT+n+'.tsv','w').write('\n'.join('\t'.join([r['cluster'],r['shirt_text'],r['kw']]+(['',r['kw']] if lang else ['',''])+['']*6+['']) for r in rows)+'\n')
    json.dump(cfg,open(OUT+n+'_cfg.json','w')); json.dump(rows,open(f'/tmp/kt/il/{n}31_rows.json','w'))
    tot+=len(rows); print(n,len(rows),[r['title'] for r in rows][:3])
print('gesamt',tot)
