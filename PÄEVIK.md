# LabBook päevik

## Arhitektuurivalik

Valisime monoliidse Django lahenduse, sest töö kallal oli väike meeskond. Monoliit on lihtsam käivitada, testida, siluda ja õppida.

## Praegune voog

Brauser → WSGI/Django → Middleware → config/urls.py → core/views.py → HttpResponse → Brauser

Andmebaas: Django MySQL-konnektor → MySQL andmebaas `labbook`.

## Django tööpuu

- `config/urls.py` – projekti peamine URL-konfiguratsioon.
- `core/views.py` – avalehe vaatefunktsioon.
- `core/urls.py` – rakenduse URL-id.
- `settings.py` – keskkonna, andmebaasi ja rakenduste seadistus.
- `manage.py` – Django halduskäsud.
- `.env` – lokaalsed saladused, Gitis ignoreeritud.
- `.env.example` – turvaline näidis keskkonnamuutujatele.

## Ennustus ja kontroll

1. Ennustus: `/` URL tagastab sisu. Tulem: HTTP 200 ja sisu `LabBook töötab!`.
2. Ennustus: `/puuduv` URL ei ole defineeritud. Tulem: HTTP 404.
3. Ennustus: MySQL ühendus kasutab andmebaasi `labbook` ja kasutajat `labbook_user`. Tulem: Django päringu tulemus kinnitas selle.

Katsejärgselt ei tehtud ohtlikke muudatusi; tööseis jäi samaks.

## Migratsioonid

Django administratsiooni, autentimise, contenttypes'i ja sessioonide migratsioonid on MySQL andmebaasis rakendatud.

## Git ja panus

Projekt töötati üksinda. Rollivahetusi ega paarisliikme panuseid ei ole.


## Miks on Django LabBook õppeprojekti jaoks sobiv valik?

1. Ma ütleks, et see ei ole, kuna 90% ajast ma ei saa aru mida ma teen ja OpenAi teab mu kõiki paroole.
2.

## Ressursikataloog

Loodud mudel `Resource` väljadega `name` ja `category`. Mudel on adminis registreeritud ning aadressil `/catalog/` kuvatakse andmebaasist pärit tabel, kasutades Django ORM-i ja HTML-malli.

Kontrollitud andmed:

1. FortiGate 60E – võrguseade
2. Cisco ISR – võrguseade
3. Projektor – Esitustehnika

Kontrolltulemused: `/catalog/` tagastas HTTP 200, olematu `/puuduv` tagastas HTTP 404 ja `/admin/` suunas sisselogimisele.