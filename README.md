# CodExa web sitesi (v2)

Canlı adres: https://cod-exa.github.io

**Ajanlar ve yeni uygulama ekleyecekler:** önce [AGENTS.md](AGENTS.md).

Site tek kaynaktan üretilir. Üretilen HTML dosyalarını elle değiştirme; bir sonraki üretimde silinir.

| Değiştirmek istediğin | Dosya |
|---|---|
| Uygulama adı, metni, mağaza kimliği, yayın durumu | `_src/apps.py` |
| Gizlilik, koşullar, destek, veri silme metinleri | `_src/legal/<klasör>__<sayfa>.json` |
| Sayfa düzeni, ana sayfa metinleri | `_src/build.py` |
| Görünüm ve davranış | `assets/v2/live.css`, `assets/v2/site.js` |

Güncel mağaza durumu: `python3 _src/durum.py`  
Üretmek için: `python3 _src/build.py`  
Yayından önce: `python3 _src/kontrol.py`

Kurallar:
- Yayına çıkan uygulamada `status` alanını sil ve `play` / `ios` kimliğini ekle. Mağaza sayfası açılmadan ekleme.
- Yasal sayfaların adresleri App Store Connect ve Play Console'da kayıtlı. Dosya adlarını değiştirme.
- Bütün metinler İngilizce ve Türkçe yazılır. Yasal sayfalarda gerçek çevirisi olan diğer diller de durur.
- `app-ads.txt` ve `google7f9ace456f4a8631.html` doğrulama dosyalarıdır; silme.

Matematik şekilleri `_src/figures.py` içinde hesaplanarak çizilir.

Yazı tipleri: Gabarito, Instrument Sans ve formüllerde STIX Two Text (SIL OFL, `assets/v2/type/`).
