# CodExa sitesi: ajan rehberi

Bu depoda çalışan her yapay zekâ ajanı (Claude, Gemini, Codex) işe başlamadan önce bu dosyanın tamamını okur.

- Canlı site: https://cod-exa.github.io (GitHub Pages, `main` dalı, yayın yaklaşık 1 dakika sürer)
- Sahibi: Erdinç, CodExa. Onunla Türkçe, kısa ve doğrudan yaz.
- Ana pazar ABD. Site önce İngilizce, yanında Türkçedir.
- **Bu depo herkese açıktır.** Buraya yazdığın her şeyi herkes okur.

## 1. İlk iş: güncel durumu denetle

Bu dosyadaki ya da `apps.py` içindeki duruma güvenme; mağazalar değişir. Her işe şununla başla (internet ister, hiçbir şeyi değiştirmez):

```
git pull --ff-only
python3 _src/durum.py
```

Araç, CodExa'nın ABD App Store ve Google Play kayıtlarını okur, siteyle karşılaştırır ve şunları listeler: sürüm ve güncelleme tarihleri, mağazada olup sitede olmayan uygulamalar, sitede bağlantısı verilen ama mağazada bulunmayan uygulamalar, mağazada kayıtlı gizlilik adresinin doğru sayfayı gösterip göstermediği.

- "SİTEDE EKSİK" → Bölüm 3 ile ekle.
- "mağazasında yok" → önce bir saat sonra yeniden dene. Sürüyorsa Erdinç'e sor, sonra kimliği kaldır.
- "gizlilik adresi başka sayfayı gösteriyor" → site hatası değildir. Mağaza panelinde Erdinç düzeltir; ona bildir.
- Araç "Durum bilinmiyor" derse siteyi değiştirme.

Aracın göremedikleri: inceleme bekleyen, reddedilen ve kapalı testteki uygulamalar. Bunları Erdinç'e sor ya da izinliyse App Store Connect ve Play Console'dan oku. Google Play araması yeni bir uygulamayı kaçırabilir; paket adını biliyorsan `https://play.google.com/store/apps/details?id=PAKET` adresini aç.

Denetim sonucunu Erdinç'e birkaç satırla söyle, sonra işe geç.

## 2. Yapı

Site tek kaynaktan üretilir. **Üretilen HTML dosyalarını elle değiştirme**, sonraki üretimde silinir.

| Ne | Nerede |
|---|---|
| Uygulama adı, metni, mağaza kimliği, durumu | `_src/apps.py` |
| Gizlilik, koşullar, destek, veri silme | `_src/legal/<klasör>__<sayfa>.json` |
| Sayfa düzeni, ana sayfa, uygulama renkleri (`FIX`), formüller (`FX`), kaldırılanlar (`KALDIRILAN`) | `_src/build.py` |
| Hesaplanarak çizilen matematik şekilleri | `_src/figures.py` |
| Görünüm, animasyon | `assets/v2/live.css`, `assets/v2/site.js` |
| Uygulama görselleri | `<klasör>/assets/` |
| Mağaza denetimi, yayın öncesi kontrol | `_src/durum.py`, `_src/kontrol.py` |

Python 3.10 ya da üstü yeter; ek paket gerekmez.

## 3. Yeni uygulama ekleme

1. **Erdinç'ten ya da projeden al:** İngilizce ve Türkçe ad, paket adı, App Store kimliği, simge, reklam, satın alma, hesap ve veri toplama bilgisi. Bilmediğini uydurma, sor.
2. **Klasör adı seç:** küçük harf, tire, İngilizce (`number-garden`). Bir kez yayımlanınca **asla değişmez**, çünkü adresi mağazalarda kayıtlıdır.
3. **Simgeyi koy:** `<klasör>/assets/app-icon.png` (ya da .jpg), 512×512, 300 KB altı. Mağazadaki simgeyle aynı olmalı.
4. **`_src/apps.py` içine bir `A(...)` kaydı ekle.** Her metin `('English','Türkçe')` çiftidir.

```python
A('klasor-adi','English Name','Türkçe Ad','numbers','assets/app-icon.png',
  ('One sentence: what you do in it.','Tek cümle: içinde ne yaparsın.'),
  ('The idea','Arkasındaki fikir'),
  ('Two or three sentences: why the idea is interesting.','İki üç cümle: fikir neden ilginç.'),
  [('Feature 1','Özellik 1'),('Feature 2','Özellik 2'),('Feature 3','Özellik 3')],
  play='com.codexa.ornek', ios='1234567890'),
```

| Alan | Anlamı |
|---|---|
| grup (4.) | `numbers paths strategy patterns shape class life`; birden çoksa boşlukla ayır |
| `play`, `ios` | Yalnızca mağaza sayfası **herkese açıksa** yaz |
| `status='soon'` | Hiçbir mağazada yoksa. Yayına çıkınca bu alanı sil, kimliği ekle |
| `play2` | Aynı oyunun ikinci Google Play paketi |
| `wide` | Geniş tanıtım görseli (isteğe bağlı) |
| `shots` | Ekran görüntüsü listesi: gerçek oyundan, İngilizce, sıkıştırılmış |
| `dele=True` | Hesap ya da silinebilir veri varsa; `delete-account` sayfası ister |
| `more` | Ek not, yine iki dilde |

5. **Yasal metinleri yaz:** `_src/legal/<klasör>__privacy.json`, `__terms.json`, `__support.json`, gerekiyorsa `__delete-account.json`. Biçim: `{"path":"<klasör>/privacy.html","docs":{"en":"<h1>…</h1>…","tr":"…"}}`. Yakın bir uygulamanınkini örnek al ama içeriği **o uygulamanın gerçek koduna göre** yaz: hangi reklam, analiz ve satın alma kütüphaneleri var, iOS ve Android farkı, veri silme yolu, çocuklara yönelik mi, güncelleme tarihi, iletişim (exaque2@gmail.com). Kodda olmayanı yazma, olanı gizleme.
6. **İsteğe bağlı:** `build.py` içinde `FIX` ile renk, `FX` ile formül; `figures.py` içinde şekil. Formül ve şekil matematikçe doğru olmalı; şekil elle çizilmez, hesaplanır.
7. **Bölüm 5'teki kontrolleri çalıştır**, sonucu Erdinç'e göster, onayıyla yayımla.
8. **Yayından sonra mağazaya yazılacak adresleri Erdinç'e ver:**
   - Gizlilik: `https://cod-exa.github.io/<klasör>/privacy.html`
   - Destek: `https://cod-exa.github.io/<klasör>/support.html`
   - Koşullar: `https://cod-exa.github.io/<klasör>/terms.html`
   - Veri silme (varsa): `https://cod-exa.github.io/<klasör>/delete-account.html`
   - Tanıtım: `https://cod-exa.github.io/<klasör>/`

Mağaza gizlilik sayfasını inceleme sırasında açar. Yasal sayfalar **mağazaya gönderimden önce** yayında olmalıdır.

## 4. Güncelleme ve kaldırma

- **Uygulama güncellendi:** özellik metni hâlâ doğru mu? Reklam, analiz ya da satın alma değiştiyse gizlilik metnini ve tarihini aynı gün güncelle.
- **Uygulama kaldırılacak:** yalnızca Erdinç isterse. Mağazada yayındaysa yasal sayfaları kaldırma. Değilse `apps.py` kaydını sil, klasörü ve yasal JSON dosyalarını kaldır, klasör adını `KALDIRILAN` listesine ekle; eski adresler ürün listesine yönlenir.
- **Kaldırılmış projeler, geri ekleme:** Path Atlas, Magnetic Maze, Pixel Garden.
- **Karıştırma:** `vibecam` = CurveSight (iOS), `vibecam-android` = VibeCam (Google Play). İki ayrı gizlilik metni vardır. Tallystone, 2048'in gelişmiş halidir; Google Play'deki 2048 ayrı bir uygulamadır.

## 5. Üret, denetle, yayımla

```
python3 _src/build.py       # sayfaları üretir
python3 _src/kontrol.py     # kırık bağlantı, eksik metin, gizli dosya
python3 -m http.server 8000 # http://localhost:8000 adresinden gözle bak
```

Gözle bak: ana sayfa, ürün listesi, değişen uygulamanın sayfası ve gizlilik sayfası. Her biri İngilizce ve `?lang=tr`, telefon (360 px) ve bilgisayar genişliğinde. Yatay taşma, konsol hatası ya da karışık dil olmamalı.

**`main` dalına göndermek siteyi yayımlar. Erdinç açıkça "yayına al" demeden gönderme.** Onun Mac'inde yayın, `_site/yayinla.command` dosyasına çift tıklanarak yapılır. `--force` kullanma. Yayından 1-2 dakika sonra canlı adresi açıp değişikliği gör; görmeden "yayında" deme.

## 6. Yapma

- Parola, API anahtarı, imza dosyası (`.jks .p12 .p8 .mobileprovision`), `.env`, eksik ya da hata listesi, mağaza yazışması koyma. Eksikler Mac'teki `_site/EKSIKLER.md` dosyasında tutulur.
- Dosya ve klasör adı değiştirme, yasal sayfa silme. Yazım hatalı görünen `peg-solitaire-maht-game` dahil; bu adresler mağazalarda kayıtlıdır.
- `app-ads.txt` (reklam geliri), `google7f9ace456f4a8631.html` (Google doğrulaması), `robots.txt` dosyalarını silme.
- Rakip ya da marka adı, fiyat, indirme sayısı, ödül, uydurma yorum, "en iyi", "bilimsel olarak kanıtlanmış" yazma.
- "Reklamsız", "satın alma yok", "çevrimdışı" gibi bir sözü kodda ve mağaza sayfasında doğrulamadan yazma.
- Mağazaya gönderme, Apple'a yanıt, mağaza metni değiştirme bu deponun işi değildir; her biri Erdinç'in ayrı onayını ister.

## 7. Tasarım ve dil

- Canlı ve renkli. Erdinç soluk, krem, defter görünümlü ve karanlık tasarımları reddetti. Her uygulamanın kendi parlak rengi vardır.
- Tıklama ve ilerlemede anlamlı animasyon olur; `prefers-reduced-motion` açıksa durur.
- Yeni renk, yazı tipi, kütüphane, izleme kodu ya da çerez ekleme. Yazı tipleri depodadır, dışarıdan yüklenmez.
- Dil yalnızca `?lang=` ile taşınır; `localStorage` kullanılmaz.
- Metin sade, somut ve kısa: ne yaparsın, hangi fikir var, neden ilginç. Türkçe metin çeviri kokmasın.
- Düğme ve bağlantılar klavyeyle kullanılabilir, yazı kontrastı yeterli olmalı.

## 8. Bitirirken

Erdinç'e şunları bildir: ne değişti, `durum.py` ve `kontrol.py` ne dedi, onun yapması gereken ne kaldı. Kural ya da yapı değiştiyse bu dosyayı da güncelle.
