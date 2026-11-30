# Deployment status / Telepítési állapot

Reviewed / Frissítve: **2026-12-01**.

## English

**Repository consolidation is not a request to redeploy the working system.**
On December 1 the existing `feat/frontend-request-correlation` work was merged
into `main` as `2ae9fcf4b668af708ffba83cb084950d1615e2df`. Its merge tree is exactly
the feature tree at `06d6682040e71cc558e13101b52dfaf727026a87`.
No source/configuration edits were needed to resolve the branches.

The operator previously applied supplied updates through pinned helpers and
targeted file copies on Oracle. The feature branch includes method/error-code
columns, Average/P95 trends, sample counts, paired timings, point data links and
both production telemetry origins. November 22–24 screenshots evidenced the
table/chart interactions and real frontend traffic. November 30 read-only public
checks found frontend HTTP 200, Grafana HTTP 200/database `ok`, and OPTIONS 204
with the matching allow-origin for both production domains.

Those observations are dated evidence, not a new SSH inventory, a byte-for-byte
verification of all live files, or a full test of every alert/account. The Oracle
checkout HEAD is not proof of individually deployed file versions. There is no
automatic GitHub-to-Oracle deploy. Do not pull/reset, replay installers or restart
services just to match the merged repository history.

The presentation-preparation follow-up changes documentation/diagram assets and
restores five unmodified historical JSON test fixtures outside Grafana provisioning.
It does not edit program/test code, live dashboard JSON or service configurations,
and executes no deployment, importer, alert injection or service restart.

For a genuinely new future runtime change, use the appropriate reviewed update
procedure and preserve live customizations. For the demo, the operator should
check current dashboard data, intended team-account access and Telegram delivery;
these are verification steps, not outstanding installation tasks.

## Magyar

**Az ágak rendezése nem igényli a működő rendszer újratelepítését.** December 1-jén
a meglévő `feat/frontend-request-correlation` ág bekerült a `main` ágba a fenti
merge committal. Az összevont fájltartalom pontosan a már meglévő `06d6682` állapot;
az összefésüléshez nem kellett kódot vagy konfigurációt átírni.

Az üzemeltető korábban fájlonként és rögzített telepítőkkel alkalmazta a frissítéseket.
A november 22–24-i képek a táblázatot, a párosított grafikont, a kérésazonosítós
kattintást és valódi frontendforgalmat igazoltak. November 30-án a nyilvános frontend
és Grafana állapotellenőrzése sikeres volt, és mindkét éles Origin 204-es választ kapott.

Ez nem új SSH-leltár, nem minden élő fájl verziójának bizonyítása, és nem az összes
riasztás/jogosultság teljes tesztje. A checkout HEAD nem az egyenként telepített
fájlok verziója. A merge miatt nincs `git pull`/reset-, telepítő- vagy újraindítási
teendő; automatikus GitHub → Oracle deploy nincs.

A bemutató előkészítése csak dokumentációt/ábrákat és öt korábbi, változatlan
JSON-tesztadatot érint. Program- és tesztkódot, éles dashboard-JSON-t és
szolgáltatáskonfigurációt nem módosít; éles műveletet nem hajt végre.
A régi dátumozott „pending”/„még nincs merge” bejegyzések történeti állapotok.
Valódi későbbi működési változáshoz továbbra is ellenőrzött frissítés kell.
