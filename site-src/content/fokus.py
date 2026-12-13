# Fokus-Branchen 2027: eigene Website-Vorlage (ms), Marketing-Jahr (year) und Suchbegriffe im Titel.
from content.branchen import BRANCHEN as _ALT

NEU = [
  dict(
    slug="malerbetrieb", name="Malerbetriebe", icon="i-brush", c="#1d6fa5", ms="mal",
    title="Website und Marketing für Malerbetriebe | vertriebsportal.ch",
    desc="Website für dein Malergeschäft: Vorher-nachher-Referenzen, Offertanfrage mit Fotos, Fassaden und Innenräume, Google Ads in deiner Region. Ab einmalig CHF 350.",
    h1="Website und Marketing für Malerbetriebe",
    lead="Wer streichen lässt, holt mehrere Offerten ein und vergleicht vorher online. Wir bauen dir eine Website, die mit Vorher-nachher-Bildern überzeugt und Offertanfragen mit Fotos gleich mitliefert.",
    who="Malergeschäfte, Gipser, Fassadenbau, Tapezierer, Spritzwerke",
    pains=[
      ("Offerten werden verglichen", "Private Eigentümer holen meist zwei bis drei Offerten ein. Wer online sauber, seriös und mit echten Referenzen auftritt, wird eher angefragt."),
      ("Anfragen ohne Besichtigungsfahrt", "Mit Fotos und Raumangaben direkt im Formular kannst du viele Offerten vorbereiten, ohne für jede Anfrage hinzufahren."),
      ("Verwaltungen und Architekten", "Für Mieterwechsel und Sanierungen suchen Verwaltungen zuverlässige Partner. Eine klare Seite für Geschäftskunden zeigt, dass du auch grössere Aufträge stemmst."),
    ],
    builds=[
      ("i-globe", "Website mit Vorher-nachher-Referenzen", "Innenräume, Fassaden, Tapeten und Spezialtechniken mit Bildern, dazu eine Offertanfrage mit Foto-Upload.", "website-erstellen-lassen"),
      ("i-target", "Google Ads für dein Einzugsgebiet", "Anzeigen auf Suchbegriffe wie «Maler + Ort» oder «Fassade streichen», nur in deinen Gemeinden.", "google-ads"),
      ("i-image", "Grafiken für Baustellentafel und Fahrzeug", "Einheitliche Vorlagen in deinem Design, digital und für den Druck.", "grafikdesign-video"),
      ("i-search", "Gefunden werden bei «Maler + Ort»", "SEO-Grundlagen und Tipps für dein Google-Unternehmensprofil mit Bewertungen und Fotos.", "seo"),
    ],
    year=[("Januar bis März", "Innenarbeiten und Planung", "Ruhige Monate für Innenräume nutzen, Fassaden für den Frühling offerieren."),
          ("April bis Juni", "Fassadensaison", "Fassaden und Aussenarbeiten bewerben, Referenzen vom Vorjahr zeigen."),
          ("Juli bis September", "Lernende und Fachkräfte", "Lehrstellen und Stellen ausschreiben, Mieterwechsel auf Ende September."),
          ("Oktober bis Dezember", "Innenräume vor den Festtagen", "«Frisch gestrichen vor Weihnachten» und Offerten für das neue Jahr.")],
    faq=[
      ("Was kostet eine Website für einen Malerbetrieb?", "Mit dem Website-Start 2027 bekommst du eine einseitige Website auf Basis unserer Maler-Vorlage für einmalig CHF 350 zzgl. MWST. Grössere Websites mit mehreren Seiten offerieren wir nach Umfang."),
      ("Brauche ich viele Fotos?", "Ein paar gute Vorher-nachher-Bilder deiner Arbeiten reichen für den Start, gerne vom Handy. Wir sagen dir, worauf du achten solltest."),
      ("Können Kunden Fotos der Räume mitschicken?", "Ja. Das Anfrageformular nimmt Fotos und Angaben zu Räumen oder Fassade auf, damit du die Offerte besser vorbereiten kannst."),
      ("Bekomme ich damit sicher mehr Aufträge?", "Das kann niemand seriös versprechen. Wir liefern eine fachgerecht gebaute Website. Wie viele Anfragen entstehen, hängt von Angebot, Region und Wettbewerb ab."),
    ],
  ),
  dict(
    slug="coiffeur-barbershop", name="Coiffeur und Barbershop", icon="i-scissors", c="#8a6a33", ms="cb",
    title="Website für Coiffeur, Friseur und Barbershop | vertriebsportal.ch",
    desc="Website für deinen Coiffeur-Salon oder Barbershop: Preisliste, Team, Online-Terminbuchung, Instagram-Ads und Gutschein-Grafiken. Festpreise in CHF.",
    h1="Website und Marketing für Coiffeur und Barbershop",
    lead="Neue Kundinnen und Kunden suchen ihren Coiffeur oder Barber auf Google und Instagram. Wir bauen dir eine Website mit Preisliste und Terminbuchung und sorgen dafür, dass du in deiner Stadt gesehen wirst.",
    who="Coiffeur-Salons, Friseure, Barbershops, Hair Studios, Brautstyling",
    pains=[
      ("Termine statt Telefon", "Während du schneidest, kannst du nicht ans Telefon. Eine Online-Terminbuchung oder Anfrage nimmt Termine auch abends und am Sonntag entgegen."),
      ("Der Stil muss sichtbar sein", "Kunden wählen nach Bildern. Eine Galerie mit deinen Schnitten und ein starker Instagram-Auftritt zeigen, wofür dein Salon steht."),
      ("Leere Lücken im Kalender", "Montagvormittag oder Januar sind oft ruhig. Gezielte Aktionen und Gutscheine füllen genau diese Zeiten."),
    ],
    builds=[
      ("i-globe", "Website mit Preisliste und Terminbuchung", "Leistungen, Preise, Team und Galerie. Ein bestehendes Buchungstool binden wir ein, sonst bauen wir eine Terminanfrage.", "website-erstellen-lassen"),
      ("i-target", "Instagram- und Facebook-Ads", "Anzeigen für Menschen in deiner Umgebung, zum Beispiel für neue Kunden oder ruhige Wochentage.", "social-media-werbung"),
      ("i-image", "Gutscheine und Social-Media-Beiträge", "Gutschein-Grafiken, Aktionsposts und Story-Vorlagen in deinem Salon-Design.", "grafikdesign-video"),
      ("i-search", "Gefunden werden bei «Coiffeur + Ort»", "SEO-Grundlagen und Tipps für dein Google-Unternehmensprofil mit Bewertungen und Fotos.", "seo"),
    ],
    year=[("Januar bis März", "Gutscheine einlösen lassen", "Nach Weihnachten kommen viele Gutscheine zurück. Neue Kunden willkommen heissen und zum Wiederkommen einladen."),
          ("April bis Juni", "Hochzeits- und Eventsaison", "Brautstyling, Abschlussfeiern und Sommerlook bewerben."),
          ("Juli bis September", "Ruhige Wochen füllen", "Aktionen für bestimmte Wochentage und Stammkunden-Angebote."),
          ("Oktober bis Dezember", "Gutscheine verkaufen", "Weihnachtsgutscheine früh bewerben, Festtagstermine rechtzeitig buchen lassen.")],
    faq=[
      ("Was kostet eine Website für einen Coiffeur oder Barbershop?", "Mit dem Website-Start 2027 bekommst du die Vorlage als einseitige Website, angepasst an deinen Salon, für einmalig CHF 350 zzgl. MWST. Mit Grafiken, Google- und Social-Ads-Setup kostet das Paket «Sichtbar in der Region» CHF 1’970."),
      ("Können Kunden direkt online einen Termin buchen?", "Ja. Nutzt du bereits ein Buchungstool, binden wir es ein. Sonst bauen wir eine einfache Terminanfrage, die du bestätigst."),
      ("Lohnt sich Instagram-Werbung für einen Salon?", "Für einen Salon zählt das Bild. Anzeigen in deiner Umgebung können neue Kundinnen und Kunden auf dich aufmerksam machen. Wie viele daraus werden, hängt von Angebot, Lage und Budget ab."),
      ("Muss ich Fotos selbst liefern?", "Fotos deiner Arbeiten und deines Salons wirken am besten und sind schnell mit dem Handy gemacht. Wir sagen dir, worauf du achten solltest."),
    ],
  ),
  dict(
    slug="cafe-gastronomie", name="Cafés und Gastronomie", icon="i-cup", c="#8b5e3c", ms="cafe",
    title="Website für Café und Restaurant erstellen lassen | vertriebsportal.ch",
    desc="Website für dein Café oder Restaurant mit Karte, Öffnungszeiten, Reservation und Events, dazu Social-Media-Kampagnen und Grafiken. Festpreise in CHF.",
    h1="Website und Marketing für Cafés und Gastronomie",
    lead="Bevor Gäste kommen, schauen sie kurz aufs Handy: Ist offen? Was gibt es? Kann ich reservieren? Wir bauen dir eine Website, die diese Fragen in Sekunden beantwortet und Lust macht vorbeizukommen.",
    who="Cafés, Bäckerei-Cafés, Bistros, Restaurants, Bars, Hofläden",
    pains=[
      ("Die wichtigsten Infos in Sekunden", "Öffnungszeiten, Karte, Anfahrt und Reservation müssen auf dem Handy sofort sichtbar sein, nicht in einem PDF versteckt."),
      ("Events und Saison füllen", "Brunch, Saisonkarte, Live-Musik oder Terrassenstart: Mit Anzeigen in deiner Umgebung erfahren Menschen rechtzeitig davon."),
      ("Bilder, die Appetit machen", "Gute Fotos und kurze Videos wirken stärker als jeder Text. Ein einheitlicher Look macht dich wiedererkennbar."),
    ],
    builds=[
      ("i-globe", "Website mit Karte, Öffnungszeiten und Reservation", "Karte, Frühstück, Events, Anfahrt und eine Reservationsanfrage. Ein bestehendes Reservationstool binden wir ein.", "website-erstellen-lassen"),
      ("i-target", "Kampagnen für Events und Saison", "Social-Media-Anzeigen für Menschen in deiner Nähe, passend zum Anlass.", "social-media-werbung"),
      ("i-image", "Grafiken und kurze Videos", "Beiträge, Aushänge, Tafel-Vorlagen und ein kurzes Video für besondere Anlässe.", "grafikdesign-video"),
      ("i-search", "Gefunden werden bei «Café + Ort»", "SEO-Grundlagen und Tipps für dein Google-Unternehmensprofil mit aktuellen Öffnungszeiten.", "seo"),
    ],
    year=[("Januar bis März", "Ruhige Monate beleben", "Mittagsangebote, Abo-Karten oder Kurse bewerben."),
          ("April bis Juni", "Terrassenstart", "Saisonkarte und Terrasse ankündigen, Ostern und Muttertag nutzen."),
          ("Juli bis September", "Sommer und Touristen", "Sichtbar sein für Gäste, die neu in der Gegend sind."),
          ("Oktober bis Dezember", "Firmenessen und Gutscheine", "Weihnachtsessen, Apéros und Gutscheine früh bewerben.")],
    faq=[
      ("Was kostet eine Website für ein Café?", "Mit dem Website-Start 2027 bekommst du die Vorlage als einseitige Website, angepasst an dein Café, für einmalig CHF 350 zzgl. MWST. Grössere Websites offerieren wir nach Umfang."),
      ("Kann ich die Karte selbst ändern?", "Wenn sich die Karte oft ändert, planen wir das so, dass du sie einfach anpassen kannst. Das besprechen wir bei der Bestellung."),
      ("Lohnt sich Werbung für ein Café?", "Für Events, neue Angebote und den Saisonstart kann sie sinnvoll sein, weil sie Menschen in der Nähe erreicht. Ob es sich lohnt, hängt von Angebot und Budget ab."),
      ("Macht ihr auch Onlineshops oder Bestellsysteme?", "Für Onlineshops und Bestellsysteme erstellen wir dir eine Offerte nach Umfang."),
    ],
  ),
  dict(
    slug="kosmetikstudio", name="Kosmetikstudios", icon="i-spark", c="#b5577a", ms="kos",
    title="Website und Marketing für Kosmetikstudios | vertriebsportal.ch",
    desc="Website für dein Kosmetik-, Nail- oder Beautystudio mit Behandlungen, Preisen und Terminbuchung, dazu Instagram-Ads und Gutschein-Grafiken. Festpreise in CHF.",
    h1="Website und Marketing für Kosmetik- und Beautystudios",
    lead="Kundinnen suchen Behandlungen in ihrer Nähe und wollen Preise, Bilder und freie Termine sehen. Wir bauen dir eine ruhige, hochwertige Website und machen dein Studio auf Instagram und Google sichtbar.",
    who="Kosmetikstudios, Nail-Studios, Wimpern- und Brauenstudios, Massage, Day-Spa",
    pains=[
      ("Vertrauen vor der ersten Behandlung", "Wer zum ersten Mal kommt, will wissen, wer behandelt, wie es abläuft und was es kostet. Klare Infos und echte Bilder schaffen Vertrauen."),
      ("Termine einfach buchen", "Eine Terminbuchung oder Anfrage rund um die Uhr erspart dir Nachrichten zwischen zwei Behandlungen."),
      ("Gutscheine als Umsatz", "Gutscheine sind bei Beauty-Behandlungen beliebt. Gut gestaltet und rechtzeitig beworben, werden sie zu einer wichtigen Einnahmequelle."),
    ],
    builds=[
      ("i-globe", "Website mit Behandlungen und Terminbuchung", "Behandlungen mit Dauer und Preis, Über-mich-Seite, Galerie und Terminbuchung oder -anfrage.", "website-erstellen-lassen"),
      ("i-target", "Instagram- und Facebook-Ads", "Anzeigen für Kundinnen in deiner Region, zum Beispiel für neue Behandlungen oder Gutscheine.", "social-media-werbung"),
      ("i-image", "Gutscheine, Preislisten und Beiträge", "Grafiken im Design deines Studios für Instagram, Aushang und Gutscheinkarten.", "grafikdesign-video"),
      ("i-search", "Gefunden werden bei «Kosmetikstudio + Ort»", "SEO-Grundlagen und Tipps für dein Google-Unternehmensprofil.", "seo"),
    ],
    year=[("Januar bis März", "Valentinstag und Neustart", "Gutscheine zum Valentinstag am 14. Februar und Pflege-Angebote für den Jahresstart."),
          ("April bis Juni", "Hochzeits- und Sommersaison", "Braut-Pakete, Muttertag am 9. Mai 2027 und Sommer-Behandlungen."),
          ("Juli bis September", "Neue Kundinnen gewinnen", "Erstbehandlungs-Angebote und Empfehlungsaktionen."),
          ("Oktober bis Dezember", "Gutscheine zu Weihnachten", "Weihnachtsgutscheine ab November bewerben.")],
    faq=[
      ("Was kostet eine Website für ein Kosmetikstudio?", "Mit dem Website-Start 2027 bekommst du die Vorlage als einseitige Website, angepasst an dein Studio, für einmalig CHF 350 zzgl. MWST."),
      ("Kann ich mein bestehendes Buchungstool behalten?", "Ja. Wir binden dein Buchungstool nach Möglichkeit ein. Wenn du keines hast, bauen wir eine einfache Terminanfrage."),
      ("Dürfen wir Vorher-nachher-Bilder zeigen?", "Nur mit Einverständnis der Kundin und ohne Versprechen, die du nicht halten kannst. Für Werbeaussagen bist du verantwortlich."),
      ("Wie bekomme ich mehr Bewertungen auf Google?", "Bitte zufriedene Kundinnen aktiv um eine Bewertung, zum Beispiel mit einem QR-Code an der Kasse. Gekaufte oder erfundene Bewertungen sind tabu."),
    ],
  ),
  dict(
    slug="autohandel", name="Autohaus und Occasionen", icon="i-tag", c="#c23a22", ms="ah",
    title="Website für Autohaus und Occasionshandel | vertriebsportal.ch",
    desc="Website für dein Autohaus oder deinen Autoverkaufsplatz: Fahrzeugübersicht, Finanzierung, Eintausch und Probefahrt-Anfrage, dazu Kampagnen und Videos. CHF.",
    h1="Website und Marketing für Autohäuser und Occasionshandel",
    lead="Autokäufer vergleichen lange online, bevor sie vorbeikommen. Wir bauen dir eine Website, die deine Fahrzeuge zeigt, Vertrauen schafft und den Weg zur Probefahrt kurz macht.",
    who="Autohäuser, Markenhändler, Occasionshandel, Autoverkaufsplätze, Wohnmobil- und Motorradhandel",
    pains=[
      ("Unabhängig von Plattformen", "Inserate auf grossen Plattformen sind wichtig, aber dort steht dein Angebot neben dem der Konkurrenz. Die eigene Website stärkt den Direktkontakt."),
      ("Vertrauen beim Autokauf", "Garantie, Prüfung, Finanzierung und echte Ansprechpartner sind beim Occasionskauf entscheidend. Das muss sofort sichtbar sein."),
      ("Eintausch und Ankauf", "Viele Käufer haben ein Auto zum Eintauschen. Ein Ankaufsformular bringt dir zusätzliche Fahrzeuge und Gespräche."),
    ],
    builds=[
      ("i-globe", "Website mit Fahrzeugübersicht und Probefahrt", "Fahrzeuge, Finanzierung, Eintausch, Team und Anfrageformulare. Die Anbindung einer Inserate-Plattform klären wir im Auftrag.", "website-erstellen-lassen"),
      ("i-target", "Kampagnen für Fahrzeuge und Ankauf", "Google- und Social-Media-Anzeigen für Modelle, Aktionen oder den Fahrzeugankauf in deiner Region.", "google-ads"),
      ("i-image", "Fahrzeug-Grafiken und Videos", "Beiträge für neue Fahrzeuge und ein kurzes Video für den Verkaufsplatz.", "grafikdesign-video"),
      ("i-search", "Gefunden werden bei «Occasionen + Ort»", "SEO-Grundlagen für Marken, Modelle und deinen Standort.", "seo"),
    ],
    year=[("Januar bis März", "Neues Jahr, neues Auto", "Lagerfahrzeuge und Finanzierungsangebote bewerben."),
          ("April bis Juni", "Frühlingssaison", "Cabrio, Wohnmobil und Familienautos, Ankauf von Eintauschfahrzeugen."),
          ("Juli bis September", "Ferien und Modellwechsel", "Vorführwagen und Auslaufmodelle sichtbar machen."),
          ("Oktober bis Dezember", "Allrad und Jahresende", "Winterfahrzeuge und Lagerräumung vor dem Jahreswechsel.")],
    faq=[
      ("Was kostet eine Website für ein Autohaus?", "Mit dem Website-Start 2027 bekommst du die Vorlage als einseitige Website für einmalig CHF 350 zzgl. MWST. Für die automatische Anbindung deiner Fahrzeuge an eine Inserate-Plattform erstellen wir eine Offerte."),
      ("Können meine Fahrzeuge automatisch angezeigt werden?", "Oft ja, je nachdem, welche Schnittstellen deine Plattform anbietet. Das klären wir im Auftrag."),
      ("Lohnen sich Google Ads für Occasionen?", "Für Marken, Modelle und den Ankauf können Suchanzeigen sinnvoll sein. Das Werbebudget zahlst du direkt an Google, Ergebnisse können wir nicht garantieren."),
      ("Macht ihr auch Videos vom Verkaufsplatz?", "Ja, ein kurzes Werbevideo für Social Media und Anzeigen kostet CHF 980 zzgl. MWST."),
    ],
  ),
]

EXTRA = {
  "handwerk": dict(ms="hw", c="#9a5b1e", title="Website und Marketing für Handwerker | vertriebsportal.ch",
    year=[("Januar bis März", "Aufträge für den Frühling sichern", "Viele planen Renovationen über den Winter. Jetzt sichtbar sein, wenn Offerten eingeholt werden."),
          ("April bis Juni", "Hochsaison", "Referenzen zeigen, Anfragen schnell beantworten, Google Ads in der Region."),
          ("Juli bis September", "Lehrstellen und Fachkräfte", "Karriereseite und Stelleninserate für Lernende und Mitarbeitende."),
          ("Oktober bis Dezember", "Winterarbeiten und Planung", "Innenausbau und Service bewerben, Auftritt fürs neue Jahr erneuern.")]),
  "autogarage": dict(ms="gar", title="Website für Autogaragen und Werkstätten | vertriebsportal.ch",
    year=[("Januar bis März", "Service und MFK", "Service-Termine und MFK-Vorbereitung für die ruhigen Wochen bewerben."),
          ("April bis Juni", "Sommerreifen", "Reifenwechsel ab Ostern, Klimaservice vor dem Sommer."),
          ("Juli bis September", "Ferien-Check", "Fahrzeug-Check vor den Ferien und Lehrstellen für Automobil-Berufe."),
          ("Oktober bis Dezember", "Winterreifen", "Faustregel «von O bis O»: Reifenwechsel im Oktober rechtzeitig planen lassen.")]),
}

ORDER = ["handwerk", "malerbetrieb", "coiffeur-barbershop", "cafe-gastronomie", "kosmetikstudio", "autohandel", "autogarage",
         "agentur", "dienstleister", "praxis", "immobilien", "versicherung-finanzen"]


def alle():
    by = {b["slug"]: dict(b) for b in _ALT}
    for b in NEU:
        by[b["slug"]] = b
    for k, v in EXTRA.items():
        by[k].update(v)
    return [by[s] for s in ORDER]
