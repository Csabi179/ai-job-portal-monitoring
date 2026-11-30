# MatchWise monitoringarchitektúra és adatfolyamok

[English diagram and guide](README.en.md) · [Dokumentációjegyzék](../README.md)

Frissítve: 2026. december 1. Az ábra a monitoring működését mutatja, nem az
alkalmazás valamennyi belső függőségét. A magyar változat megmarad, és elkészült
az önálló angol megfelelője is.

![MatchWise monitoringarchitektúra, magyar](matchwise-stack.svg)

- [Szerkeszthető magyar draw.io](matchwise-stack.drawio)
- [Nagyítható magyar SVG](matchwise-stack.svg)
- [Szerkeszthető angol draw.io](matchwise-stack.en.drawio)
- [Angol SVG](matchwise-stack.en.svg)

## Komponensek és elhelyezés

A React frontend a Vercelen hosztolt, a böngészőben futó alkalmazás. Az Express
backend és a Pino-naplók a Renderen futnak; a Supabase az alkalmazásadatokat és
a külön Metrics API-t szolgáltatja. Az Oracle-on hat alap Compose-szolgáltatás
és a public profil Caddy szolgáltatása fut. A Python gyűjtők és a böngészős
fogadó systemd-szolgáltatások, nem új alkalmazáskonténerek.

## Fő adatfolyamok

1. Böngésző, 60 másodperces jelentések → Caddy → helyi Python-fogadó.
2. Összesítések → Prometheus; v2 kérésnapló → Alloy → Loki.
3. Render Pino → Logs API → deduplikáló gyűjtő → JSONL → Alloy → Loki.
4. Render Metrics API → erőforrásgyűjtő → .prom → Node Exporter → Prometheus.
5. Oracle host- és gyűjtőmetrikák, Blackbox HTTP-próbák és Supabase-scrape:
   a verziózott konfiguráció szerint 60 másodperces mintavétel.
6. PromQL/LogQL → Grafana és 16 állandó riasztás → Telegram-csapatcsoport.
7. Csapat/üzemeltető → HTTPS Caddy → Grafana-bejelentkezés és tényleges fiókjogok.

A párosított grafikon közös Request ID alapján dolgozik, mindkét időt ugyanahhoz
a böngészős kérésindításhoz rendelve. A külön Average/P95 trend eltérő
megfigyelési halmazokat összesít naplóidő szerint. Az ID nem streamcímke.

## Hozzáférés és értelmezési korlátok

A www és a www nélküli éles domain külön engedélyezett Origin. A publikus
webelérés a Caddy 80/443 portján történik; a belső végpontok loopbacken maradnak.
A Grafana-fiókok és jogosultságok az adatbázisban vannak; a dashboard láthatósága
nem jelent adatforrásszintű elkülönítést.

A böngészős részletkorlát 64/csomag, a részletes lekérdezésé 1000 naplósor/oldal.
Hiányzó adat nem nulla. Vercel host CPU/RAM, Web Vitals és belső AI-span nincs.
A DB-tranzakciók nem HTTP-kérésszámok; egy sikeres próba nem teljes üzleti teszt.
A saját VM teljes kiesését az azon futó monitoring nem tudja megbízhatóan jelezni.

## Szerkesztés és ellenőrzés

A draw.io fájlok a szerkeszthető dokumentációs források, az SVG-k a bemutatóhoz
használható exportok. Mindkét nyelvnél ellenőrzött az XML, az egyedi ID, a szülői
befoglalás és a derékszögű útvonalak; a megjelenést helyben renderelve is átnéztük.
Éles konfigurációt vagy dashboardot ehhez nem változtattunk.

A `build_stack_diagram.py` változatlanul megőrzött **régi novemberi generátor**,
nem a most frissített ábra forrása. Futtatása a magyar ábrát a régi modellre
írná vissza, ezért a mostani bemutatóábrák frissítésére ne használd. A kód
átírása kívül esik a kizárólag dokumentációs kérésen. A korábbi bizonyítékokat
a [tesztnapló](../monitoring-tests.md) őrzi.
