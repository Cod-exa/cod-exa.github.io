#!/usr/bin/env python3
"""CodExa sitesini üretir. Kullanım: python3 _src/build.py
Uygulama bilgisi: _src/apps.py   Yasal metinler: _src/legal/*.json   Görünüm: assets/v2/"""
import os,json,html,re,glob
from apps import APPS,GROUPS
from figures import FIG,tour
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BASE='https://cod-exa.github.io/'; V='3.1'; MAIL='exaque2@gmail.com'
e=lambda s:html.escape(s,quote=True)
def u(t,tag='span',cls=''): c=f' class="{cls}"' if cls else ''; return f'<{tag}{c} data-u="en">{t[0]}</{tag}><{tag}{c} data-u="tr" lang="tr">{t[1]}</{tag}>'
def T(t,tag='span',cls=''): return u((e(t[0]),e(t[1])),tag,cls) if t[0]!=t[1] else (f'<{tag}>{e(t[0])}</{tag}>' if tag!='span' else e(t[0]))
PLAY='https://play.google.com/store/apps/details?id='; IOS='https://apps.apple.com/app/id'
MARK='<rect x="1" y="1" width="14" height="14" rx="3" fill="#ff85b8"/><path d="M24 1l8 14H16z" fill="#2b46f2"/><circle cx="8" cy="25" r="7" fill="#2ad196"/><rect x="17" y="18" width="15" height="14" rx="7" fill="#1b1440"/>'
ICON='<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -3 39 39"><rect x="-3" y="-3" width="39" height="39" rx="9" fill="#ffce1f"/>'+MARK+'</svg>'
COL='yellow orange pink green sky cobalt violet'.split()
FIX={'hanoikulesi':'cobalt','one-line-math-game':'orange','lights-out':'violet','compoundia':'pink','numbeats':'sky','vibecam':'green','stackingbalance':'yellow','mothbreak':'orange','nimmaster':'pink','atsatranci':'yellow','grid-heist-vault-breaker':'orange','classtings':'violet','visual-timer':'orange','math-meadow':'green','carpma-oyunu':'sky','vibecam-android':'violet','kakuro':'cobalt','kenken':'pink','2048':'orange','resonant':'sky','robokinematics':'cobalt'}
col=lambda s:'c-'+FIX.get(s,COL[[a['slug'] for a in APPS].index(s)%7])
LIVE=[a for a in APPS if a['status']=='live']
def page(path,title,desc,body,cur='',extra='',noindex=False,plain=False,c='c-yellow'):
    d=path.count('/'); r='/' if path=='404.html' else '../'*d; canon=BASE+(path[:-10] if path.endswith('index.html') else path)
    nav=[('products.html',('Apps','Uygulamalar'),'apps'),('index.html#teachers',('For teachers','Öğretmenler için'),''),('index.html#about',('About','Hakkında'),'')]
    n=''.join(f'<a href="{r}{h}"{" aria-current=page" if k and k==cur else ""}>{T(t)}</a>' for h,t,k in nav)
    out=f'''<!doctype html>
<html lang="en" data-ui="en" data-title-en="{e(title[0])}" data-title-tr="{e(title[1])}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title[0])}</title><meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{canon}"><link rel="icon" href="{r}assets/v2/icon.svg" type="image/svg+xml">
<meta property="og:title" content="{e(title[0])}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}assets/v2/share.png"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffce1f">
<link rel="preload" href="{r}assets/v2/type/gabarito-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/v2/live.css?v={V}">{extra}
</head>
<body{" class=plain" if plain else ""}>
<a class="skip" href="#main">{T(('Skip to content','İçeriğe geç'))}</a>
<div class="enter {c}" aria-hidden="true"></div><div class="rods" aria-hidden="true"></div>
<header class="top {c}"><div class="w"><a class="logo" href="{r}index.html"><svg viewBox="0 0 33 33" aria-hidden="true">{MARK}</svg>CodExa</a><nav aria-label="Main">{n}</nav><div class="lang"><button type="button" value="en" aria-pressed="true" aria-label="English">EN</button><button type="button" value="tr" aria-pressed="false" aria-label="Türkçe">TR</button></div></div></header>
<main id="main">
{body}
</main>
<footer class="foot c-cobalt"><div class="w"><div><h2>CodExa</h2><p>{T(('Math, logic and classroom apps, made in Türkiye.','Matematik, mantık ve sınıf uygulamaları. Türkiye’de yapılıyor.'))}</p><p><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h3>{T(('Explore','Keşfet'))}</h3><ul><li><a href="{r}products.html">{T(('All apps','Bütün uygulamalar'))}</a></li><li><a href="{r}index.html#teachers">{T(('For teachers','Öğretmenler için'))}</a></li><li><a href="{r}index.html#about">{T(('About','Hakkında'))}</a></li></ul></div>
<div><h3>{T(('Help and privacy','Destek ve gizlilik'))}</h3><ul><li><a href="{r}support.html">{T(('Support by app','Uygulamaya göre destek'))}</a></li><li><a href="{r}privacy_policy.html">{T(('General privacy policy','Genel gizlilik politikası'))}</a></li></ul></div></div></footer>
<script src="{r}assets/v2/site.js?v={V}"></script>
</body>
</html>
'''
    f=os.path.join(R,path); os.makedirs(os.path.dirname(f),exist_ok=True); open(f,'w',encoding='utf-8').write(out)
def stores(a,big=False):
    n=e(a['name'][0]); c=['btn','btn alt'] if big else ['','']; o=[]
    L=[]
    if a['ios']: L.append((IOS+a['ios'],'App Store'))
    if a['play']: L.append((PLAY+a['play'],'Google Play'))
    if big and a['play2']: L.append((PLAY+a['play2'],('Google Play: classic edition','Google Play: klasik sürüm')))
    for i,(h,t) in enumerate(L):
        lab=t if isinstance(t,tuple) else (t,t)
        o.append(f'<a{" class="+chr(34)+c[min(i,1)]+chr(34) if big else ""} href="{h}" rel="noopener"{"" if big else f" aria-label={chr(34)}{n}, {e(lab[0])}{chr(34)}"}>{T(lab)}</a>')
    return ''.join(o) or f'<span class="soon">{T(("Coming soon","Yakında"))}</span>'
def ic(a,r='',s=56): return f'<img class="ic" src="{r}{a["slug"]}/{a["icon"]}" alt="" width="{s}" height="{s}" loading="lazy">'
def card(a,r=''):
    t=' '.join([*a['name'],*a['line'],*a['idea']]).replace('İ','i').lower()
    return f'<article class="app {col(a["slug"])}" data-g="{" ".join(a["groups"])}" data-t="{e(t)}">{ic(a,r)}<div><h3><a href="{r}{a["slug"]}/index.html">{T(a["name"])}</a></h3><p class="id">{T(a["idea"])}</p></div><p class="d">{T(a["line"])}</p><div class="st">{stores(a)}</div></article>'
by={a['slug']:a for a in APPS}
# ---------- ana sayfa
FX={'hanoikulesi':'2<sup>5</sup> − 1 = 31','lights-out':'1 + 1 = 0','compoundia':'<i>P</i>(7) = 6/36','numbeats':'<i>F<sub>n</sub></i> = <i>F</i><sub><i>n</i>−1</sub> + <i>F</i><sub><i>n</i>−2</sub>','vibecam':'<i>y</i> = <i>a</i> cosh(<i>x</i>/<i>a</i>)','stackingbalance':'1/2 + 1/4 + 1/6 + …','mothbreak':'1 + 2 + 1 ≥ 3',
'kakuro':'1 + 2 + 4 = 7','kenken':'3 × 4 = 2 × 6','math-crosswords':'7 + 5 = 12 = 3 × 4','2048':'2<sup>11</sup> = 2048','carpma-oyunu':'7 × 8 = 56','math-meadow':'2 + 3 = 5','robokinematics':'<i>τ</i> = <i>m g x</i>','runesequence':'<i>a<sub>n</sub></i> = 2<i>a</i><sub><i>n</i>−1</sub>','mathroyale':'(<i>x</i> − <i>a</i>)<sup>2</sup> + (<i>y</i> − <i>b</i>)<sup>2</sup> = <i>r</i><sup>2</sup>','vibecam-android':'<i>dx</i>/<i>dt</i> = <i>σ</i>(<i>y</i> − <i>x</i>)','nimmaster':'13 = 3 × 4 + 1','mangala':'12 × 4 = 48'}
fx=lambda s,c='':f'<span class="fx {c}">{FX[s]}</span>' if s in FX else ''
TOUR=tour()
touch=lambda s:f'<button class="touch" type="button" aria-label="Play the figure: {e(by[s]["idea"][0])}">{FIG[s]()}</button>' if s!='lights-out' else f'<div class="touch">{FIG[s]()}</div>'
P=[('hanoikulesi','l',('Every point is one way to arrange five disks. The shortest solution is a straight walk down one side.','Her nokta beş diskin bir dizilişi. En kısa çözüm, bir kenar boyunca dümdüz iniş.')),
('one-line-math-game','s',('Two corners have an odd number of lines. Start at one, finish at the other.','İki köşede tek sayıda çizgi birleşir. Birinden başla, ötekinde bitir.')),
('lights-out','',('Press a light twice and nothing has changed.','Bir ışığa iki kez basarsan hiçbir şey değişmemiş olur.')),
('compoundia','',('Two dice, 36 results. Seven has the most ways to happen.','İki zar, 36 sonuç. En çok yolu olan sayı yedi.')),
('numbeats','',('Fibonacci outside, primes inside, played as one rhythm.','Dışta Fibonacci, içte asallar; tek bir ritim olarak.')),
('vibecam','l',('Mark a few points on a photo and find the curve that fits them. This one is a hanging cable.','Fotoğrafta birkaç nokta işaretle, onlara uyan eğriyi bul. Bu, asılı bir kablo.')),
('stackingbalance','s',('The top block hangs entirely past the edge, and the pile still stands.','En üstteki blok kenarın tamamen dışında, yığın yine de ayakta.'))]
plates=''.join(f'<article class="tile {k} {col(s)}">{touch(s)}<div><div class="t"><h3>{T(by[s]["idea"])}</h3>{fx(s)}</div><p>{T(d)}</p><a class="go" href="{s}/index.html"><img src="{s}/{by[s]["icon"]}" alt="" width="40" height="40">{T(by[s]["name"])}</a></div></article>' for s,k,d in P)
dots=''.join(f'<rect class="sq" data-c="{c}" x="{c%8+.04}" y="{c//8+.04}" width=".92" height=".92" rx=".2"/>' for c in range(64))
teach=[by[s] for s in ('classtings','visual-timer','math-meadow','carpma-oyunu')]
home=f'''<section class="c-yellow"><div class="w hero"><div><h1>{T(('Mathematics you can touch','Dokunabildiğin matematik'))}</h1>
<p class="sub">{T(('CodExa makes apps that turn one mathematical idea at a time into something to play with, on iPhone, iPad and Android.','CodExa, her seferinde tek bir matematik fikrini oynanacak bir şeye dönüştüren uygulamalar yapar. iPhone, iPad ve Android’de.'))}</p>
<div class="row"><a class="btn" href="products.html">{T(('See all apps','Bütün uygulamalar'))}</a><a class="btn alt" href="#teachers">{T(('For teachers','Öğretmenler için'))}</a></div></div>
<div class="tour" data-tour="{json.dumps(TOUR)}"><svg viewBox="0 0 8 8" role="img" aria-label="A knight visiting all 64 squares of a chessboard once">{dots}<path class="path" d=""/><circle class="head" r=".2" cx="-1" cy="-1"/></svg><p><span class="cap" aria-live="polite"></span><button type="button">{T(('Start somewhere else','Başka yerden başlat'))}</button></p></div></div></section>
<section id="ideas"><div class="w sec" style="padding-bottom:clamp(40px,5vw,72px)"><h2 class="big">{T(('One idea, one app','Bir fikir, bir uygulama'))}</h2><p class="intro">{T(('Tap any figure. Each one moves by the rule it is about.','Bir şekle dokun. Her biri, anlattığı kurala göre hareket eder.'))}</p></div><div class="mosaic">{plates}</div></section>
<section class="sec nim"><div class="w two"><div><h2 class="big">{T(('Can you take the last rod?','Son çubuğu alabilir misin?'))}</h2><p class="intro">{T(('Take one, two or three rods. Then it is my turn. Whoever takes the last one wins.','Bir, iki ya da üç çubuk al. Sonra sıra bende. Son çubuğu alan kazanır.'))} <a href="nimmaster/index.html">{T(('Nim Master takes the idea further.','Nim Master bu fikri ileri götürür.'))}</a></p></div>
<div><svg viewBox="0 0 476 130" role="img" aria-label="13"></svg><p class="say" aria-live="polite"></p><div class="take"><button class="btn" type="button">{T(('Take 1','1 al'))}</button><button class="btn" type="button">{T(('Take 2','2 al'))}</button><button class="btn" type="button">{T(('Take 3','3 al'))}</button></div><div class="more"><button type="button" data-show>{T(('Show me why','Nedenini göster'))}</button><button type="button" data-again hidden>{T(('Start over','Baştan başla'))}</button></div></div></div></section>
<section class="sec" id="teachers"><div class="w two"><div><h2 class="big">{T(('In the classroom','Sınıfta'))}</h2><p class="intro">{T(('A planner for the paperwork, a timer the whole class can read, and practice that fits between two activities.','Evrak işleri için bir planlayıcı, bütün sınıfın okuyabildiği bir zamanlayıcı ve iki etkinlik arasına sığan alıştırmalar.'))}</p></div><div class="slim">{''.join(card(a) for a in teach)}</div></div></section>
<section class="sec c-violet"><div class="w two" style="align-items:center"><div><h2 class="big">{T(('Point a camera at an equation','Kamerayı bir denkleme çevir'))}</h2><p class="intro">{T(('CurveSight measures the mathematics in a photo: the curve of a bridge, the symmetry of a flower, the ratio in a shell.','CurveSight fotoğraftaki matematiği ölçer: köprünün eğrisini, çiçeğin simetrisini, kabuğun oranını.'))}</p><div class="row" style="margin-top:36px"><a class="btn" href="vibecam/index.html">{T(('See CurveSight','CurveSight’ı gör'))}</a></div></div>
<div class="trio">{''.join(f'<img src="vibecam/assets/shots/en_0{i}.jpg" alt="CurveSight screenshot {i}" width="420" height="910" loading="lazy">' for i in (1,2,3))}</div></div></section>
<section class="sec" id="about"><div class="w two"><h2 class="big">{T(('Made by a teacher','Bir öğretmen yapıyor'))}</h2><div><p class="state">{T(('CodExa is the studio of Erdinç Topal, a mathematics teacher in Türkiye. The apps grow out of questions students ask, and answer them with something to move instead of a page to read.','CodExa, Türkiye’de matematik öğretmenliği yapan Erdinç Topal’ın stüdyosudur. Uygulamalar öğrencilerin sorularından doğar ve okunacak bir sayfa yerine kurcalanacak bir şeyle yanıt verir.'))}</p><p class="intro">{T(('Teaching with one of our apps, or missing one you need? Write to us.','Uygulamalarımızdan biriyle ders mi işliyorsun ya da eksik bir şey mi var? Bize yaz.'))} <a href="mailto:{MAIL}">{MAIL}</a></p></div></div></section>'''
ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"Organization","name":"CodExa","url":BASE,"email":MAIL,"logo":BASE+"assets/v2/share.png"})+'</script>'
page('index.html',('CodExa: mathematics you can touch','CodExa: dokunabildiğin matematik'),'Math, logic and classroom apps for iPhone, iPad and Android. Each one turns a single mathematical idea into something to play with.',home,extra=ld)
# ---------- katalog
fl=f'<button type="button" value="all" aria-pressed="true">{T(("All","Hepsi"))}</button>'+''.join(f'<button type="button" value="{k}" aria-pressed="false">{T(v)}</button>' for k,v in GROUPS.items())
order=sorted(APPS,key=lambda a:(a['status']!='live',not(a['ios'] and a['play'])))
page('products.html',('All apps | CodExa','Bütün uygulamalar | CodExa'),f'{len(LIVE)} math, logic and classroom apps from CodExa, sorted by the idea behind each one.',f'''<section class="c-yellow page"><div class="w" style="padding-block:clamp(28px,5vw,72px) 36px"><h1>{T(('All apps','Bütün uygulamalar'))}</h1><p class="intro">{T((f'{len(LIVE)} to install today, {len(APPS)-len(LIVE)} on the way.',f'{len(LIVE)} tanesini bugün yükleyebilirsin, {len(APPS)-len(LIVE)} tanesi yolda.'))}</p>
<div class="filters" role="group" aria-label="Filter">{fl}</div><input class="find" type="search" placeholder="Search by name or idea" aria-label="Search by name or idea" data-ph-en="Search by name or idea" data-ph-tr="Ada ya da fikre göre ara"></div></section>
<section class="w" style="padding-block:clamp(36px,5vw,72px) 120px"><p class="none" hidden>{T(('Nothing matches. Try a shorter word or choose All.','Eşleşen yok. Daha kısa bir sözcük dene ya da Hepsi’ni seç.'))}</p><div data-cat>{''.join(card(a) for a in order)}</div></section>''','apps')
# ---------- uygulama sayfaları
LG=[('privacy.html',('Privacy','Gizlilik')),('terms.html',('Terms','Koşullar')),('support.html',('Support','Destek')),('delete-account.html',('Delete account or data','Hesap veya veri silme'))]
def has(s): return [(f,t) for f,t in LG if os.path.exists(f'{R}/_src/legal/{s}__{f[:-5]}.json')]
for a in APPS:
    s=a['slug']; rel=[b for b in APPS if b is not a and set(b['groups'])&set(a['groups'])]; rel.sort(key=lambda b:(b['status']!='live',b['groups'][0]!=a['groups'][0])); rel=rel[:3]
    if s in FIG: vis=touch(s)+(f'<p style="margin-top:20px">{fx(s)}</p>' if s in FX else '')
    elif s=='atsatranci': vis='<svg class="fig" viewBox="0 0 400 400" data-fig="trace" role="img" aria-label="A closed knight’s tour of the chessboard"><polyline class="hot" style="stroke-width:5" points="'+' '.join(f'{c%8*50+25},{c//8*50+25}' for c in TOUR+TOUR[:1])+'"/>'+''.join(f'<circle class="ful" cx="{c%8*50+25}" cy="{c//8*50+25}" r="3"/>' for c in range(64))+f'<circle class="dot" cx="{TOUR[0]%8*50+25}" cy="{TOUR[0]//8*50+25}" r="12"/></svg>'; vis=f'<button class="touch" type="button" aria-label="Draw the tour again">{vis}</button>'
    elif s in FX: vis=f'<p class="eqb" style="--n:{max(9,len(re.sub(chr(60)+"[^>]+>","",FX[s])))}">{fx(s,"eq")}</p>'
    elif a['wide']: vis=f'<img class="pic" src="{a["wide"]}" alt="">'
    else: vis=''
    b=f'''<div class="{col(s)}"><div class="w crumb"><a href="../products.html">{T(('All apps','Bütün uygulamalar'))}</a></div>
<section class="w ahead{'' if vis else ' solo'}"><div><img class="ic" src="{a['icon']}" alt="" width="76" height="76"><h1>{T(a['name'])}</h1><p class="sub">{T(a['line'])}</p><div class="row">{stores(a,True)}</div>{f'<p class="note">{T(a["more"])}</p>' if a['more'] else ''}</div>{f'<div>{vis}</div>' if vis else ''}</section></div>
<section class="sec"><div class="w two"><h2 class="mid">{T(a['idea'])}</h2><p class="state">{T(a['why'])}</p></div></section>'''
    if a['shots']: b+=f'<section class="w" style="padding-bottom:clamp(72px,9vw,144px)"><div class="shots" tabindex="0" role="region" aria-label="Screenshots">'+''.join(f'<img src="{x}" alt="{e(a["name"][0])} screenshot {i}" loading="lazy">' for i,x in enumerate(a['shots'],1))+'</div></section>'
    elif a['wide'] and 'class="pic"' not in vis: b+=f'<section><img class="wide" src="{a["wide"]}" alt="" loading="lazy"></section>'
    b+=f'''<section class="sec" style="padding-top:0"><div class="w two"><h2 class="mid">{T(('What you do','Ne yaparsın?'))}</h2><ul class="do">{''.join(f'<li class="c-{k}">{T(x)}</li>' for k,x in zip([k for k in ('yellow','sky','green','pink') if 'c-'+k!=col(s)],a['do']))}</ul></div></section>
<section class="sec"><div class="w"><h2 class="mid" style="margin-bottom:40px">{T(('Close to this idea','Bu fikre yakın olanlar'))}</h2><div>{''.join(card(x,'../') for x in rel)}</div>
<p class="links" style="margin-top:48px">{''.join(f'<a href="{f}">{T(t)}</a>' for f,t in has(s))}</p></div></section>'''
    p=['iOS']*bool(a['ios'])+['Android']*bool(a['play']); x=''
    if p: x='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"SoftwareApplication","name":a['name'][0],"operatingSystem":', '.join(p),"applicationCategory":"EducationalApplication" if 'class' in a['groups'] or 'numbers' in a['groups'] else ("UtilitiesApplication" if a['groups'][0]=='life' else "GameApplication"),"description":a['line'][0],"url":BASE+s+'/',"author":{"@type":"Organization","name":"CodExa"}},ensure_ascii=False)+'</script>'
    page(f'{s}/index.html',(f"{a['name'][0]} | CodExa",f"{a['name'][1]} | CodExa"),a['line'][0]+' '+a['why'][0][:110].rsplit(' ',1)[0]+'…',b,extra=x,c=col(s))
# eski adresler
def redirect(path,to,name): open(f'{R}/{path}','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{name} | CodExa</title><meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{BASE}{to.replace("../","")}"><script>location.replace("{to}"+location.search)</script></head><body><p><a href="{to}">{name}</a></p></body></html>\n')
redirect('hanoi-kulesi/index.html','../hanoikulesi/index.html','Hanoi Tower')
KALDIRILAN=['path-atlas','hamiltonian-path-puzzle-math-game','magneticmaze','pixel-garden']  # siteden çıkan projeler: eski adresleri listeye gider
for k in KALDIRILAN:
    for f in ('index','privacy','terms','support','delete-account'): os.makedirs(f'{R}/{k}',exist_ok=True); redirect(f'{k}/{f}.html','../products.html','All apps')
page('404.html',('Page not found | CodExa','Sayfa bulunamadı | CodExa'),'This page does not exist.',f'''<section class="c-yellow page"><div class="w" style="padding-block:clamp(40px,8vw,120px)"><h1>{T(('This page is not here','Bu sayfa burada yok'))}</h1><p class="intro">{T(('The address may have changed. Every app is in the list.','Adres değişmiş olabilir. Bütün uygulamalar listede.'))}</p><div class="row" style="margin-top:32px"><a class="btn" href="/products.html">{T(('See all apps','Bütün uygulamalar'))}</a></div></div></section>''',noindex=True)
# ---------- destek dizini
page('support.html',('Support by app | CodExa','Uygulamaya göre destek | CodExa'),'Support, privacy and data deletion pages for every CodExa app.',f'''<section class="c-yellow page"><div class="w" style="padding-block:clamp(28px,5vw,72px) clamp(40px,5vw,72px)"><h1>{T(('Support','Destek'))}</h1><p class="intro">{T(('Find your app below, or write to us with the app name and your device.','Aşağıdan uygulamanı bul ya da uygulamanın adı ve cihazınla birlikte bize yaz.'))} <a href="mailto:{MAIL}">{MAIL}</a></p></div></section>
<section class="w" style="padding-bottom:120px"><ul class="sup">{''.join(f'<li><b>{ic(a,"",40)}<span>{T(a["name"])}</span></b><span class="links">'+''.join(f'<a href="{a["slug"]}/{f}">{T(t)}</a>' for f,t in has(a["slug"]))+'</span></li>' for a in sorted(APPS,key=lambda a:a["name"][0].lower()))}</ul></section>''')
# ---------- yasal sayfalar
n=0
for f in sorted(glob.glob(f'{R}/_src/legal/*.json')):
    d=json.load(open(f)); path=d['path']; s=path.split('/')[0] if '/' in path else None; app=by.get('hanoikulesi' if s=='hanoi-kulesi' else s); fn=path.split('/')[-1]
    key={'terms_tr.html':'terms.html','privacy_tr.html':'privacy.html','support-ios.html':'support.html'}.get(fn,fn); lab=dict(LG).get(key,('Privacy','Gizlilik'))
    nm=app['name'] if app else ('CodExa','CodExa'); blocks=d['docs']; first='en' if 'en' in blocks else list(blocks)[0]
    doc=''.join(f'<article class="doc" data-d="{l}" lang="{l}"{" dir=rtl" if l in("ar","fa","ur") else ""}{"" if l==first else " hidden"}>{h}</article>' for l,h in blocks.items()) if len(blocks)>1 or first!='all' else f'<article class="doc">{blocks["all"]}</article>'
    side=''.join(f'<li><a href="{g}"{" aria-current=page" if g==key else ""}>{T(t)}</a></li>' for g,t in (has(s) if s else []))
    top=f'<div class="w crumb"><a href="{"index.html" if s else "index.html"}">{T(nm) if s else "CodExa"}</a></div>'
    page(path,(f'{lab[0]}: {nm[0]} | CodExa',f'{lab[1]}: {nm[1]} | CodExa'),f'{lab[0]} information for {nm[0]}.',f'{top}<div class="w legal"><aside aria-label="Pages"><ul>{side}</ul></aside><div>{doc}</div></div>',plain=True,c=col(app['slug']) if app else 'c-yellow'); n+=1
urls=['','products.html','support.html']+[a['slug']+'/' for a in APPS]
open(f'{R}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{x}</loc></url>' for x in urls)+'</urlset>\n'); open(f'{R}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(f'{R}/assets/v2/icon.svg','w').write(ICON)
print(len(APPS),'uygulama',n,'yasal sayfa')
