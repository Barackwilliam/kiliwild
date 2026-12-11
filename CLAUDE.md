# CLAUDE.md — Kili Wild Adventure (website)

Faili hili ni "kumbukumbu" ya project. Linasomwa kiotomatiki mwanzoni mwa kila session. Ni chanzo kikuu cha ukweli kuhusu project hii: lisome kwanza, liamini, na liweke likiwa sahihi.

## 🔒 Sheria za kudumu (Claude: soma na fuata hizi kila session)

### A. Mwanzo wa session
- Soma faili hili lote kabla ya kufanya kitu chochote.
- Kama sehemu zilizo chini bado zina [placeholders]: chunguza code, jaza kila sehemu, commit na push, kisha eleza kwa ufupi ulichojaza.
- Kama faili tayari limejazwa: eleza kwa mistari 3-5 hali ilivyo sasa na hatua inayofuata, kisha uliza tuanze na nini. Usianze kazi kabla ya jibu.
- Usisome files nyingi bila sababu. Soma tu zinazohitajika kwa kazi iliyopo, ili kuokoa token.

### B. Wakati wa kazi
- Fuata Maamuzi muhimu na Conventions zilizo hapa chini. Usizijadili upya bila sababu.
- Ukitaka kufanya kitu kinachopingana na faili hili, uliza kwanza.
- Kabla ya mabadiliko makubwa (kufuta files, kubadilisha database schema, kubadilisha stack, ku-install dependencies mpya), eleza mpango kwa ufupi na usubiri ukubaliwe.
- Kazi ikiwa na hatua nyingi, fanya hatua moja baada ya nyingine na uthibitishe kila moja inafanya kazi.
- Majibu yawe mafupi na ya moja kwa moja. Usirudie code nzima kama umebadilisha mistari michache tu.

### C. Ku-update faili hili (kiotomatiki)
- Kila unapokamilisha kazi kamili (feature, bug fix, refactor, au badiliko la muundo), update faili hili KABLA ya ku-commit, na mabadiliko yake yaingie kwenye commit ile ile.
- Sehemu za ku-update: Hali ilivyo sasa, Hatua zinazofuata, Maamuzi muhimu, Bugs zinazojulikana, na Stack / Muundo / Commands / Env vars zikibadilika.
- Usi-update kwa kila badiliko dogo (typo, mstari mmoja). Ni kwa kila kazi iliyokamilika tu.
- Ukiambiwa "tumemaliza": fanya update ya mwisho, commit, push, kisha onyesha kwa ufupi ulichobadilisha.

### D. Ubora wa faili hili
- Andika hali ya sasa tu, sio historia.
- Lisizidi mistari ~200. Likikaribia, fupisha na ondoa maelezo yaliyopitwa na wakati.
- Usiguse sehemu ambazo hazijabadilika.
- KAMWE usiweke password, API keys, tokens, au data binafsi humu.

### E. Git
- Commit messages ziwe wazi, kwa mfano: `feat: ongeza ukurasa wa Day Trips`, `fix: rekebisha bei ya Rongai`.
- Fuata Git workflow iliyo kwenye Conventions (branch kwanza, `main` baada ya mwenye project kuidhinisha).
- Usi-commit `.env`, `db.sqlite3`, `media/`, `staticfiles/` au files zenye siri.

## 📌 Project ni nini
Website ya **Kili Wild Adventure**, kampuni ya utalii ya Moshi & Arusha (mwanzilishi: Daniel Bwire Steven). Inaonyesha safari za Kilimanjaro, Mount Meru, safari za mbugani na combo, kwa bei za makundi, itinerary na maelezo kamili. Lengo kuu: mgeni a-book safari moja kwa moja kupitia **WhatsApp**. Imetengenezwa na JamiiTek kwa ajili ya mteja.

## 🛠️ Tech stack
- **Lugha:** Python 3.12, HTML (Django templates), CSS na JavaScript ya kawaida (hakuna build step)
- **Frontend:** Django templates + `static/css/site.css` + `static/js/site.js`. Fonts: Fraunces, Manrope, Caveat, JetBrains Mono (Google Fonts)
- **Backend:** Django 5.2 (app moja: `tours`)
- **Database:** Supabase Postgres (`DATABASE_URL`); SQLite ikiwa haipo (kwa local)
- **Picha (media):** Supabase Storage bucket ya umma, kupitia S3 API (`django-storages` + `boto3`); `media/` ya local ikiwa keys hazipo
- **Auth:** Django admin tu (`/admin/`, theme ya `django-unfold` yenye design ya Kili Wild), hakuna akaunti za wageni
- **Hosting / Deploy:** Render (`build.sh`, `gunicorn config.wsgi`), static kupitia WhiteNoise
- **Huduma za nje:** WhatsApp (`wa.me` links), Supabase, Google Fonts. Hakuna malipo mtandaoni.

## 📁 Muundo wa project
```
config/                 # settings.py (env vars, storage, cache), urls.py (sitemap, robots), wsgi.py
tours/models.py         # Package, PriceTier, ItineraryDay, Inclusion, Destination, FAQ, GalleryPhoto
tours/views.py          # kurasa zote; public_page = cache ya dakika 10; deck_packages() = kadi za hero ya home
tours/seed_data.py      # maudhui ya mwanzo: packages 12, destinations 8, FAQ 19, maelezo ya picha za gallery
tours/showcase.py       # data ya home: SLIDES, MAP_PLACES (ramani inayoongea), ZONES (summit story), WILDLIFE
tours/signals.py        # inafuta page cache kila kitu kikibadilishwa kwenye admin
tours/management/commands/seed_kiliwild.py   # kupakia data na picha
tours/context_processors.py                  # WhatsApp link, menu, mawasiliano kwa templates zote
templates/base.html     # header, sidebar ya simu (drawer), footer, schema.org
templates/admin/        # login.html (login maalum), index.html (dashboard); data: dashboard_callback kwenye tours/admin.py
templates/tours/        # kurasa + partials: _hero_*.html (hero ya kila ukurasa), _cta.html (alfajiri), _summit, _wild, _map
static/                 # css/site.css, css/admin.css (sura ya admin), js/site.js, js/admin.js (bottom bar ya admin kwenye simu), img/ (slides, zones, wild, map, why, logo, favicon)
seed_photos/            # picha 82 za mteja (zimeboreshwa kwa AI); chanzo cha picha za DB
```

## ▶️ Jinsi ya ku-run
```
pip install -r requirements.txt
cp env.example .env                       # weka DJANGO_DEBUG=True kwa local
python manage.py migrate
python manage.py seed_kiliwild            # --reset (andika upya maudhui) | --refresh-photos (pakia picha upya) | --no-gallery
python manage.py createsuperuser
python manage.py runserver
python manage.py test tours               # tests 8
```
Build ya Render: `./build.sh` (install, collectstatic, migrate). Start: `gunicorn config.wsgi`.

## 🔑 Environment variables
Majina tu, bila values. Values zinakaa kwenye `.env` (haiko kwenye git) au Environment ya Render.
- `DJANGO_DEBUG`: True kwa local, False production
- `DJANGO_SECRET_KEY`: secret ya Django (lazima production)
- `ALLOWED_HOSTS`: domains, zikitenganishwa kwa koma (`RENDER_EXTERNAL_HOSTNAME` inaongezwa yenyewe)
- `DATABASE_URL`: Supabase Postgres (Session pooler)
- `DB_CONN_MAX_AGE`, `DB_SSLMODE`: hiari, mipangilio ya database
- `SUPABASE_PROJECT_REF`, `SUPABASE_BUCKET`, `SUPABASE_S3_REGION`, `SUPABASE_S3_ACCESS_KEY_ID`, `SUPABASE_S3_SECRET_ACCESS_KEY`: picha kwenye Supabase Storage
- `CACHE_DIR`: hiari, mahali pa page cache (default `/tmp/kiliwild-cache`)
- `WHATSAPP_NUMBER`, `CONTACT_PHONE`, `CONTACT_EMAIL`, `INSTAGRAM_URL`, `FACEBOOK_URL`: mawasiliano yanayoonekana kwenye site (zina defaults kwenye settings.py)

## 🧭 Maamuzi muhimu
- Booking zote kupitia WhatsApp, hakuna malipo mtandaoni, kwa sababu ndiyo njia ya kawaida kwa wateja wa Tanzania na mteja aliomba hivyo.
- Maudhui yote (bei, itinerary, FAQ, destinations, gallery) yako kwenye database na yanahaririwa kwenye admin, ili mteja abadilishe bila developer; `seed_data.py` ni mwanzo tu.
- Picha kwenye Supabase Storage (S3 API), kwa sababu Render haina disk ya kudumu.
- CSS na JS za kawaida bila framework wala build step, ili site iwe nyepesi na rahisi ku-deploy.
- Public pages zina cache ya dakika 10 (file cache ya workers wote), inayofutwa kwa signals kila admin anapohariri, kwa kasi bila bei za zamani.
- Kila ukurasa mkuu una hero yake ya kipekee: home = kadi za kuteleza (#13), Kilimanjaro = expedition, Safari = darubini, Meru = topo, Destination = jarida, About = tao, Gallery = polaroid, mwisho wa kila ukurasa = alfajiri.
- Picha za WhatsApp zimekuzwa kwa AI (EDSR x2) nje ya site, kwa sababu picha asili hazijapatikana.
- Lugha ya UI ni Kiingereza (wageni wa kimataifa), na lafudhi za Kiswahili (Karibu, Twende, majina ya wanyama).
- Animations zote zinazimwa kwa `prefers-reduced-motion`.
- Admin ni django-unfold (menu kwenye `UNFOLD` ya settings.py) yenye rangi/fonts za Kili Wild, ili mteja ahariri kwa urahisi. Render ni Python 3.12: unfold imefungwa kwenye 0.110.1 (0.111+ inahitaji Python 3.13).

## 📐 Conventions
- **Naming:** snake_case (Python), kebab-case/BEM-fupi kwa CSS classes (mfano `sw-card`, `xh-exp`), `data-*` attributes kwa JS hooks
- **Mtindo wa code:** kila sehemu ya JS ni IIFE ndani ya `site.js`; animations za scroll ziko kwenye loop moja ya `requestAnimationFrame`; partials za template zinaanza na `_`
- **Lugha ya UI:** Kiingereza, na maneno ya Kiswahili kama lafudhi
- **Git workflow:** kazi kwenye branch `claude/laughing-heisenberg-am0nvd`, kisha fast-forward `main` baada ya mwenye project kuidhinisha (Render inadeploy kutoka `main`)
- **Kabla ya commit:** `python manage.py test tours` lazima ipite; angalia muonekano kwenye simu (390px na 375×667) na kompyuta
- **Epuka:** kuweka siri kwenye code; herufi za mstari mwembamba (outline) zisizosomeka; blur na vivuli vizito juu ya picha; kuandika upya historia ya `main` (force-push)

## ✅ Hali ilivyo sasa
Imekamilika:
- Kurasa zote: Home, Kilimanjaro, Mount Meru, Safari, Combo, ukurasa wa kila package, Destinations 8, Gallery, About, Contact, 404, sitemap, robots
- Packages 12 zenye bei za makundi, itinerary yenye mwinuko/umbali/masaa, graph ya mwinuko, FAQ, booking ya WhatsApp yenye makadirio ya bei
- Home: hero ya kadi za kuteleza, safari ya kileleni (summit story), wanyama, ramani inayoongea, marquee, postcards
- Sidebar ya simu, header ya uwazi, animations, cache, schema.org, Instagram/Facebook
- Admin mpya: login yenye picha, dashboard (takwimu, tiles za vitendo, packages/destinations), sidebar ya makundi, kuhariri kwa tabs
- Mawasiliano: WhatsApp/simu 0750 910 158, email info@jamiitek.com
- Picha 82 zimeboreshwa (AI + rangi) ndani ya `seed_photos/` na `static/img/`

Inaendelea:
- Deploy ya Render + Supabase (inafanywa na mwenye project)

## 🐛 Bugs zinazojulikana
- Hakuna bug ya code inayojulikana.
- Data: Rongai 7 days haina bei (inaonyesha "On request").
- Data: itinerary za Lemosho, Marangu, Rongai na Meru 3 days ni za kawaida za njia hizo (mteja hakutuma zake).

## 🎯 Hatua zinazofuata (kwa kipaumbele)
1. Kukamilisha deploy ya Render, kisha kuendesha `python manage.py seed_kiliwild --refresh-photos` kwenye Shell ya Render ili picha zilizoboreshwa ziende Supabase
2. Kuunganisha domain ya mteja (Render → Custom Domains)
3. Kupata kutoka kwa mteja: bei ya Rongai, itinerary halisi, packages za Day Trips, picha asili (kama "Document" au Google Drive)
4. Kuongeza ukurasa/packages za Day Trips (category ipo, imefichwa hadi package ya kwanza iongezwe)

Ilisasishwa mwisho: 2026-12-11
