#!/usr/bin/env python3
"""Yayından önce: kırık iç bağlantı, eksik metin ve sızmaması gereken dosya var mı? Çıkış kodu 0: temiz."""
import os,re,sys,glob,html
from urllib.parse import urlparse,unquote
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,'_src')
from apps import APPS,GROUPS
H=[]; n=0
for f in glob.glob('**/*.html',recursive=True):
    t=open(f,encoding='utf-8',errors='ignore').read()
    for a in re.findall(r'(?:href|src)="([^"]+)"',t):
        a=html.unescape(a); u=urlparse(a); n+=1
        if u.scheme in('mailto','data','tel') or (u.scheme and u.netloc!='cod-exa.github.io'): continue
        p=unquote(u.path); p=p.lstrip('/') if u.netloc or p.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
        p=p if p not in('','.') else 'index.html'; p+='/index.html' if os.path.isdir(p) else ''
        if not os.path.exists(p): H.append(f'{f}: kırık bağlantı {a}')
        elif u.fragment and p.endswith('.html') and f'id="{u.fragment}"' not in open(p,encoding='utf-8').read(): H.append(f'{f}: bölüm yok {a}')
for a in APPS:
    s=a['slug']
    for k in('name','line','idea','why'):
        if len(a[k])!=2 or not all(x.strip() for x in a[k]): H.append(f'{s}: {k} İngilizce ve Türkçe olmalı')
    if len(a['do'])!=3: H.append(f'{s}: üç özellik olmalı')
    if set(a['groups'])-set(GROUPS): H.append(f'{s}: bilinmeyen grup')
    if (a['status']=='live')!=bool(a['play'] or a['ios']): H.append(f'{s}: yayın durumu ile mağaza kimliği uyuşmuyor')
    for f in('privacy','terms','support')+(('delete-account',) if a['dele'] else ()):
        if not os.path.exists(f'_src/legal/{s}__{f}.json'): H.append(f'{s}: yasal metin yok: {f}')
    for f in[a['icon'],a['wide']]+a['shots']:
        if f and not os.path.exists(f'{s}/{f}'): H.append(f'{s}: görsel yok: {f}')
for f in('app-ads.txt','google7f9ace456f4a8631.html'):
    if not os.path.exists(f): H.append(f'silinmiş: {f}')
GIZLI=re.compile(rb'BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY|gh[pousr]_[0-9A-Za-z]{30}|AIza[0-9A-Za-z_-]{35}')
for d,_,F in os.walk('.'):
    if d.startswith('./.git'): continue
    for f in F:
        p=os.path.join(d,f)
        if f.endswith(('.jks','.keystore','.p12','.p8','.mobileprovision')) or f.startswith('.env') or GIZLI.search(open(p,'rb').read()): H.append(f'GİZLİ DOSYA OLABİLİR, YAYINLAMA: {p}')
print(f'{len(APPS)} uygulama, {n} bağlantı. '+('Temiz.' if not H else f'{len(H)} sorun:')); [print(' -',x) for x in H]; sys.exit(1 if H else 0)
