import sys, json, re
sys.path.insert(0,'/tmp/kt/kit'); import lean_kit as K
W=json.load(open('/root/.claude/projects/-home-claude-pins/b9452e81-e552-54b4-a9f4-fee22815df73/tool-results/mcp-Google_Sheets-get_values-1796115987447-0kd30t.txt'))['values']
wdb=[x for r in W for x in r if x]
def stack(id_, l, mk, lang, title, b1, shade='dark'):
    T={'en':('Sarcastic Saying Studio','Big mixed typography with a bold highlight bar. Funny saying for women, men, couples, coworkers and friends.',
             '{s}. Bold funny typography in a mix of tall and heavy letters with a highlight bar. A witty statement for everyday humor, parties and anyone who loves a good laugh.'),
       'de':('Freche Sprüche Studio','Große gemischte Typo mit kräftigem Balken. Lustiger Spruch für Damen, Herren, Paare, Kollegen und Freunde.',
             '{s}. Freche Typo aus hohen und kräftigen Buchstaben mit Balken. Ein lustiges Statement mit Humor für jeden Tag, für Feiern und alle, die gern lachen.'),
       'fr':('Studio Phrases Drôles','Grande typographie mixte avec une barre de couleur. Phrase drôle pour femme, homme, couple et amis.',
             '{s}. Typographie audacieuse avec des lettres hautes et épaisses et une barre de couleur. Une phrase pleine d humour pour la Saint-Valentin et tous les jours.'),
       'it':('Studio Frasi Divertenti','Grande tipografia mista con barra colorata. Frase divertente per donna, uomo, coppia e amici.',
             '{s}. Tipografia audace con lettere alte e spesse e una barra colorata. Una frase ironica per San Valentino e per tutti i giorni, per chi ama ridere.'),
       'es':('Estudio Frases Divertidas','Gran tipografía mixta con barra de color. Frase divertida para mujer, hombre, parejas y amigos.',
             '{s}. Tipografía llamativa con letras altas y gruesas y una barra de color. Una frase con humor para San Valentín y para cada día, para quien ama reír.')}
    br,b2,ds=T[lang]; s=' '.join(l).replace('  ',' ')
    s=s[0]+s[1:].lower()
    lines=[[l[0],'Bebas',0.11],[l[1],'Bebas',0.11],[l[2],'Archivo',0.16,None,True]]
    return K.check_row(dict(id='STACK '+id_,style='stack',shade=shade,params={'lines':lines,'top':0.06,'boxText':'#141414' if shade=='dark' else '#F4EFE6'},
        kinds=['tee','hoodie'],markets=mk,products=K.APPAREL,brand=br,title=title,b1=b1,b2=b2,desc=ds.format(s=s)))
EN=K.ALL
rows_en=[
 stack('ValWifiPassword',['LOVE IS','SHARING THE','WIFI PASSWORD'],EN,'en','Love Is Sharing The Wifi Password Funny Valentines Day','Love is sharing the wifi password - funny Valentines Day quote for nerdy couples and gamers.'),
 stack('ValMoreThanBed',['I LIKE YOU','MORE THAN','MY BED'],EN,'en','I Like You More Than My Bed Funny Valentines Couples','I like you more than my bed - funny Valentines Day quote for sleepy couples and homebodies.'),
 stack('ValPlayerTwo',['WILL YOU BE','MY','PLAYER TWO'],EN,'en','Will You Be My Player Two Funny Gamer Valentines Day','Will you be my player two - funny Valentines Day quote for gamer couples and video game fans.'),
 stack('ValOffMarket',['OFFICIALLY','OFF THE','MARKET'],EN,'en','Officially Off The Market Funny Valentines Couple','Officially off the market - funny Valentines Day quote for newly engaged, taken and married couples.'),
 stack('ValFridgeBack',['LOVE YOU','TO THE FRIDGE','AND BACK'],EN,'en','Love You To The Fridge And Back Funny Valentines Food','Love you to the fridge and back - funny Valentines Day quote for foodie couples and snack lovers.'),
 stack('ValCuddleExpert',['CERTIFIED','CUDDLE','EXPERT'],EN,'en','Certified Cuddle Expert Funny Valentines Day Humor','Certified cuddle expert - funny Valentines Day quote for boyfriends, girlfriends and cozy couples.'),
 stack('ValBrunchLanguage',['BRUNCH','IS MY LOVE','LANGUAGE'],EN,'en','Brunch Is My Love Language Funny Valentines Day','Brunch is my love language - funny Valentines Day quote for brunch fans, besties and couples.'),
 stack('ValSpoilerSingle',['SPOILER:','I AM STILL','SINGLE'],EN,'en','Spoiler I Am Still Single Funny Anti Valentines Day','Spoiler: I am still single - funny anti Valentines Day quote for happy singles.'),
 stack('ValTakeout',['DATE NIGHT','MEANS','TAKEOUT'],EN,'en','Date Night Means Takeout Funny Valentines Couples','Date night means takeout - funny Valentines Day quote for lazy couples and food lovers.'),
 stack('ValKissCaffeinated',['KISS ME','I AM','CAFFEINATED'],EN,'en','Kiss Me I Am Caffeinated Funny Valentines Coffee','Kiss me, I am caffeinated - funny Valentines Day quote for coffee lovers and baristas.'),
 stack('PleaseHoldPretending',['PLEASE HOLD','I AM PRETENDING','TO CARE'],EN,'en','Please Hold I Am Pretending To Care Funny Sarcastic','Please hold, I am pretending to care - funny sarcastic quote for coworkers and introverts.'),
 stack('MoodDoNot',["TODAY'S",'MOOD:','DO NOT'],EN,'en',"Today's Mood Do Not Funny Sarcastic Saying Humor",'Today the mood is: do not - funny sarcastic quote for grumpy mornings and tired coworkers.'),
 stack('AdultingBeginner',['ADULTING','LEVEL:','BEGINNER'],EN,'en','Adulting Level Beginner Funny Sarcastic Young Adult','Adulting level: beginner - funny sarcastic quote for graduates, students and young adults.'),
 stack('FiveBusinessDays',["I'LL BE THERE",'IN 5','BUSINESS DAYS'],EN,'en',"I'll Be There In 5 Business Days Funny Late Humor",'I will be there in 5 business days - funny sarcastic quote for the always late friend.'),
 stack('JudgingFont',['SILENTLY','JUDGING','YOUR FONT'],EN,'en','Silently Judging Your Font Funny Graphic Designer','Silently judging your font - funny sarcastic quote for graphic designers and typography nerds.'),
 stack('WorkForWeekends',['WILL WORK','FOR','WEEKENDS'],EN,'en','Will Work For Weekends Funny Sarcastic Office Humor','Will work for weekends - funny sarcastic quote for office workers and weekend lovers.'),
]+[r for x in ['water aerobics','puppy class','glassblowing','bocce','candle making'] for r in K.cant(x,'en')]
for w,t,kw in K.MINDFUL: rows_en+=K.mindful(w,t,kw,'dark')
DE=['.de']
rows_l=[
 stack('ValFeierabend',['ICH LIEB DICH','MEHR ALS','FEIERABEND'],DE,'de','Ich Lieb Dich Mehr Als Feierabend Lustig Valentinstag','Ich lieb dich mehr als Feierabend - lustiger Liebesspruch zum Valentinstag für Paare und Kollegen.'),
 stack('ValCurrywurst',['MEIN HERZ','GEHÖRT DER','CURRYWURST'],DE,'de','Mein Herz Gehört Der Currywurst Lustig Valentinstag','Mein Herz gehört der Currywurst - lustiger Spruch zum Valentinstag für Genießer und Imbiss-Fans.'),
 stack('ValWlan',['LIEBE IST','DAS WLAN','TEILEN'],DE,'de','Liebe Ist Das WLAN Teilen Lustiger Spruch Valentinstag','Liebe ist das WLAN teilen - lustiger Spruch zum Valentinstag für Nerds, Gamer und Paare.'),
 stack('ValVerschlafen',['VERLIEBT','VERLOBT','VERSCHLAFEN'],DE,'de','Verliebt Verlobt Verschlafen Lustig Valentinstag Paare','Verliebt, verlobt, verschlafen - lustiger Spruch zum Valentinstag für Langschläfer und Paare.'),
 stack('MontagWeg',['MONTAG','KANN','WEG'],DE,'de','Montag Kann Weg Lustiger Sarkastischer Spruch Büro','Montag kann weg - lustiger Spruch für Morgenmuffel, Kollegen und Wochenend-Fans.'),
 stack('ErledigtGedanken',['SCHON ERLEDIGT','IN','GEDANKEN'],DE,'de','Schon Erledigt In Gedanken Lustiger Spruch Aufschieber','Schon erledigt - in Gedanken. Lustiger Spruch für Aufschieber, Träumer und Kollegen.'),
 stack('LaeuftRueckwaerts',['LÄUFT','BEI MIR','RÜCKWÄRTS'],DE,'de','Läuft Bei Mir Rückwärts Lustiger Sarkastischer Spruch','Läuft bei mir, rückwärts - lustiger Spruch für Chaoten, Pechvögel und Lebenskünstler.'),
 stack('ValCroissantFR',['TU ES','LE BEURRE DE','MON CROISSANT'],['.fr'],'fr','Tu Es Le Beurre De Mon Croissant Humour Saint Valentin','Tu es le beurre de mon croissant - phrase drôle pour la Saint-Valentin, pour couples gourmands.'),
 stack('ValPestoIT',['SEI IL','BASILICO DEL','MIO PESTO'],['.it'],'it','Sei Il Basilico Del Mio Pesto Divertente San Valentino','Sei il basilico del mio pesto - frase divertente per San Valentino, per coppie golose.'),
 stack('ValTortillaES',['ERES LA','PATATA DE','MI TORTILLA'],['.es'],'es','Eres La Patata De Mi Tortilla Divertido San Valentín','Eres la patata de mi tortilla - frase divertida para San Valentín, para parejas que aman comer.'),
]
for w,t,kw in K.COAST: rows_l+=K.coast(w,t,kw,'dark')
for lg in ('de','fr','it','es'): rows_l+=K.moon(lg,'light')
for y in (1956,1961,1966,1971,1974,1979,1981,1984,1989,1991):
    for lg in ('de','fr','it','es'): rows_l+=K.birthday(y,lg,'light')
out={}
for n,rs in (('LA',rows_en),('LB',rows_l)):
    keep,drop=K.dedupe(rs,wdb)
    ids=[r['id'] for r in keep]; assert len(ids)==len(set(ids))
    print(n,len(rs),'keep',len(keep),'drop',[d['id'] for d in drop])
    K.save(keep,f'/tmp/kt/lean/{n}.json')
