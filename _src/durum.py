#!/usr/bin/env python3
"""Uygulamaların mağazalardaki GERÇEK durumunu denetler ve siteyle karşılaştırır.
Kullanım: python3 _src/durum.py            (internet gerekir, hiçbir şeyi değiştirmez)
Çıkış kodu 0: site güncel.  1: düzeltilecek bir şey var."""
import os,re,sys,json,html,urllib.request,urllib.error,concurrent.futures as cf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from apps import APPS
SITE='https://cod-exa.github.io/'; GELISTIRICI='6772486079'; PLAY='https://play.google.com/store/apps/'
def al(u):
    q=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Macintosh) AppleWebKit/605.1.15','Accept-Language':'en-US,en'})
    for d in range(3):
        try:
            with urllib.request.urlopen(q,timeout=40) as r: return r.status,r.read().decode('utf-8','replace'),r.url
        except urllib.error.HTTPError as e:
            if e.code in(429,500,502,503) and d<2: continue
            return e.code,'',u
        except Exception as e:
            if d==2: return 0,str(e),u
def gizlilik(t): return sorted({html.unescape(x).split('?')[0] for x in re.findall(r'https://cod-exa\.github\.io/[\w./-]*privacy[\w./-]*',t)})
def play(i):
    k,t,_=al(f'{PLAY}details?id={i}&hl=en&gl=US'); m=re.search(r'<title[^>]*>(.*?)</title>',t,re.S)
    ad=html.unescape(m[1]).replace(' - Apps on Google Play','') if m else ''; g=re.search(r'Updated on</div><div[^>]*>([^<]+)',t)
    return dict(id=i,kod=k,ad=ad,bizim='developer?id=Code-Exa' in t,tarih=g[1] if g else '?',gizlilik=gizlilik(t))
SORUN=[]; s=lambda *a:SORUN.append(' '.join(a))
k,t,_=al(f'https://itunes.apple.com/lookup?id={GELISTIRICI}&entity=software&country=us&limit=200')
if k!=200: sys.exit(f'App Store yanıt vermedi ({k}). Durum bilinmiyor; siteyi değiştirme.')
IOS={str(a['trackId']):a for a in json.loads(t)['results'] if a.get('wrapperType')=='software'}
bilinen={x for a in APPS for x in(a['play'],a['play2']) if x}
with cf.ThreadPoolExecutor(6) as h:
    PL={p['id']:p for p in h.map(play,sorted(bilinen))}; IP=dict(zip(IOS,h.map(lambda i:gizlilik(al(IOS[i]['trackViewUrl'].split('?')[0])[1]),IOS)))
if not any(p['kod']==200 for p in PL.values()): sys.exit('Google Play yanıt vermedi. Durum bilinmiyor; siteyi değiştirme.')
print(f"{'Uygulama':32}{'App Store (ABD)':26}{'Google Play':30}")
for a in APPS:
    n=a['name'][0]; i=IOS.get(a['ios'] or ''); p=PL.get(a['play'] or '')
    print(f"{n[:31]:32}{(i['version']+'  '+i['currentVersionReleaseDate'][:10]) if i else ('YAYINDA DEĞİL' if a['ios'] else '-'):26}{(p['tarih'] if p['kod']==200 else 'HTTP '+str(p['kod'])) if p else '-':30}")
    if a['ios'] and not i: s(n,'| site App Store bağlantısı veriyor ama uygulama ABD mağazasında yok:',a['ios'])
    for q in(a['play'],a['play2']):
        if q and PL[q]['kod']==404: s(n,'| site Google Play bağlantısı veriyor ama sayfa yok:',q)
        elif q and PL[q]['kod']!=200: s(n,'| Google Play yanıtı belirsiz, yeniden dene:',q,str(PL[q]['kod']))
    for magaza,G in(('App Store',IP.get(a['ios'])),('Google Play',p and p['gizlilik']),('Google Play (ikinci paket)',a['play2'] and PL[a['play2']]['gizlilik'])):
        if G is None: continue
        if not G: s(n,f'| {magaza} sayfasında cod-exa.github.io gizlilik adresi görünmüyor')
        elif f"{SITE}{a['slug']}/privacy.html" not in G: s(n,f'| {magaza} gizlilik adresi başka sayfayı gösteriyor:',', '.join(G))
siteios={a['ios'] for a in APPS if a['ios']}
for i,a in IOS.items():
    if i not in siteios: s('SİTEDE EKSİK (App Store):',a['trackName'],i,a['bundleId'])
aday=set()
for u in[PLAY+'developer?id=Code-Exa&hl=en&gl=US']+['https://play.google.com/store/search?c=apps&hl=en&gl=US&q='+q for q in('pub:%22Code-Exa%22','Code-Exa','Code-Exa%20math','Code-Exa%20puzzle','Code-Exa%20app')]: aday|=set(re.findall(r'details\?id=([\w.]+)',al(u)[1]))
with cf.ThreadPoolExecutor(6) as h:
    for p in h.map(play,sorted(aday-bilinen)):
        if p['bizim']: s('SİTEDE EKSİK (Google Play):',p['ad'],p['id'])
print('\nDüzeltilecekler:' if SORUN else '\nSite mağazalarla uyumlu.'); [print(' -',x) for x in SORUN]; sys.exit(1 if SORUN else 0)
