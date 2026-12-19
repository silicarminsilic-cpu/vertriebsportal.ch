# Website-Quellen vertriebsportal.ch

Die öffentliche Website wird statisch erzeugt (crawlbares HTML, kein Framework):

```
python3 site-src/build.py
```

Das Skript schreibt nach `public/`. Das Kundenportal (`public/portal/`), Logos, Mail-Bilder und Favicons werden nicht verändert.
Produktnamen, Preise und Einheiten liest der Build aus `server/catalog.js`. Das ist dieselbe Quelle, mit der der Server
bei der Bestellung rechnet. Paketpreise werden beim Build gegen die Summe der Bestandteile geprüft.

| Ordner | Inhalt |
|---|---|
| `build.py` | Seitengerüst, Startseite, Katalog, Produktseiten, Branchen, Leistungen, Ratgeber, Rechtsseiten, Sitemap |
| `content/produkte.py` | Texte zu jedem Produkt (Nutzen, Umfang, Ausschlüsse, Voraussetzungen, FAQ) und Website-Beispiele |
| `content/fokus.py`, `branchen.py` | Branchenseiten |
| `content/leistungen.py`, `extra.py` | Leistungsseiten und neue Ratgeber |
| `assets/site.css`, `site.js` | Designsystem (DM Sans, Navy #10243C, Blau #0755B5) und Skript ohne Bibliotheken |
| `assets/fonts/` | DM Sans (variable, WOFF2, SIL Open Font License, lokal ausgeliefert) |

## Bestellablauf

1. Öffentlicher Katalog `/produkte/` und Produktseiten `/produkte/<slug>/`, kein Login nötig.
2. «In den Warenkorb» speichert die Auswahl im Browser (`localStorage`, Schlüssel `vertriebsportal:cart`, gleiches Format wie im Portal).
   Pakete verlangen eine Branche (serverseitig Pflicht).
3. `/portal/#warenkorb` zeigt auf Login und Registrierung einen Hinweis auf den gespeicherten Warenkorb. Nach dem Anmelden öffnet das Portal direkt den Warenkorb.
4. Preise, 20% Neukundenrabatt (nicht auf `noDiscount`-Produkte wie den Website-Start) und AGB-Zustimmung prüft und berechnet ausschliesslich der Server (`server/orders.js`).

## Projektanfrage

`/anfrage/` sendet an `POST /api/inquiry` (`server/inquiry.js`):
- Validierung serverseitig, Honeypot, Mindest-Ausfüllzeit, Rate-Limit von 5 Anfragen pro Stunde (pro Instanz im Speicher und über die Datenbank).
- Speichert in der Tabelle `inquiries` (`CREATE TABLE IF NOT EXISTS`, keine bestehenden Daten betroffen). Der IP-Kurzwert wird nach 30 Tagen geleert.
- Meldung per E-Mail an `INQUIRY_TO` (Standard `support@vertriebsportal.ch`) mit Reply-To auf den Absender. Der Absender erhält keine automatische E-Mail.

## Messung

Die Seite lädt kein Analyse-Werkzeug. `site.js` schreibt Ereignisse in `window.dataLayer`:
`view_item_list`, `select_item`, `view_item`, `add_to_cart`, `begin_checkout`, `generate_lead` (erst nach erfolgreicher Server-Antwort), `cta_click`, `filter_branche`, `contact_click`.
Ein `purchase`-Event muss im Portal nach bestätigter Bestellung ergänzt werden, sobald ein Analyse-Tool mit Einwilligungsbanner eingeführt ist.
Es gibt keine Mess-IDs (GA4, Google Tag Manager, Ads); die Datenschutzerklärung müsste vorher angepasst werden.

## SEO: ein Hauptthema pro URL

| URL | Primärer Suchintent |
|---|---|
| `/` | Marketing und Webdesign für KMU Schweiz |
| `/produkte/` | Marketing-Produkte / Website Kosten (transaktional) |
| `/pakete/` | Marketing-Pakete KMU |
| `/leistungen/website-erstellen-lassen/` | Website erstellen lassen Schweiz, Landingpage erstellen lassen |
| `/leistungen/online-marketing/` | Online-Marketing / Marketing-Agentur Schweiz |
| `/leistungen/leadgenerierung/` | Leadgenerierung, Neukundengewinnung, Performance-Marketing (zusammengefasst) |
| `/leistungen/google-ads/` | Google-Ads-Agentur Schweiz |
| `/leistungen/social-media-werbung/` | Social Media Marketing Schweiz |
| `/leistungen/seo/` | SEO-Agentur Schweiz, SEO für KMU |
| `/leistungen/grafikdesign-video/` | Grafikdesign und Werbevideo |
| `/leistungen/marketing-beratung/` | Marketing-Beratung |
| `/branchen/<branche>/` | Marketing / Website für die jeweilige Branche |
| `/ratgeber/<artikel>/` | jeweils eine Frage (Kosten, Google Ads, Neukunden, Leadgenerierung, Budget …) |
| `/webdesign-liechtenstein/` | Webdesign Liechtenstein und Ostschweiz |

Bewusst **nicht** als eigene Seiten angelegt: Neukundengewinnung, Performance-Marketing und Landingpage (in die Seiten oben integriert, um Kannibalisierung zu vermeiden),
Vertriebsoptimierung, Leads kaufen und Vertrieb outsourcen (kein freigegebenes Angebot) sowie Städteseiten (kein Standort in der Schweiz).

Die Keywords sind strategische Kandidaten ohne verifizierte Suchvolumen. Sobald die Search Console verbunden ist, sollten Impressionen, Klickrate und Positionen nach URL ausgewertet werden.

## SEO-Ausbau Dezember 2026 (`content/seo2027.py`)

Themen-Cluster: Jede Leistungsseite ist ein Hub, und die Ratgeber eines Clusters verlinken darauf (und umgekehrt über «Ratgeber zum Thema»).

| Suchbegriffe (Kandidaten) | Ziel-URL |
|---|---|
| Marketing Schweiz, Marketing für KMU Schweiz | `/` |
| Digitales Marketing Schweiz, Online-Marketing Schweiz, Marketingagentur Schweiz | `/leistungen/online-marketing/` |
| Website erstellen lassen Schweiz, Websites Schweiz, Webdesign Schweiz | `/leistungen/website-erstellen-lassen/` |
| Website Kosten Schweiz | `/ratgeber/was-kostet-eine-website/` |
| Leadgenerierung Schweiz, Leads generieren, B2B-Leadgenerierung | `/leistungen/leadgenerierung/` |
| Leads Schweiz, Leads kaufen Schweiz | `/ratgeber/leads-kaufen-schweiz/` (informativ, kein Leadverkauf) |
| KI Marketing Schweiz, KI für KMU | `/ratgeber/ki-marketing-kmu-schweiz/` |
| KI-Texte SEO, KI-Inhalte Google | `/ratgeber/ki-texte-website-google/` |
| Sichtbar in ChatGPT / Google-KI-Übersicht | `/ratgeber/sichtbar-in-ki-suche/` |
| Google Ads Kosten Schweiz | `/ratgeber/google-ads-kosten-schweiz/` |
| Google Ads oder Meta Ads | `/ratgeber/google-ads-oder-meta-ads/` |
| Marketingagentur Kosten Schweiz | `/ratgeber/marketingagentur-kosten-schweiz/` |
| Digitale Marketingstrategie KMU | `/ratgeber/digitale-marketingstrategie-kmu/` |
| Google-Sichtbarkeit verbessern, lokales SEO, Google-Unternehmensprofil | `/ratgeber/google-sichtbarkeit-verbessern/` |
| Vertrieb digitalisieren KMU | `/ratgeber/vertrieb-digitalisieren-kmu/` |
| Handwerker mehr Aufträge | `/ratgeber/handwerker-mehr-auftraege/` |
| Begriffe (CPC, Lead, Conversion …) | `/ratgeber/marketing-glossar/` |

Jeder neue Artikel hat eine «Kurz gesagt»-Antwort oben (für Snippets und KI-Übersichten), ein Inhaltsverzeichnis, FAQ, passende Produkte und einen Link zur Hub-Leistung.
`/llms.txt` listet Produkte, Preise, Leistungen und Ratgeber für KI-Dienste (vorgeschlagenes Format, kein offizieller Standard).
Nächste Themen: Website für Coiffeure, Autogarage online Termine, Newsletter für KMU, Instagram für lokale Geschäfte, Bewertungen gewinnen. Pro Monat ein Artikel; Prioritäten nach Search-Console-Daten anpassen.
