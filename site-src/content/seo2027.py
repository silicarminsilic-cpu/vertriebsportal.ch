# SEO-Ausbau Dezember 2026: Themen-Cluster, Long-Tail-Ratgeber, Glossar.
# Grundsätze: eine Suchabsicht pro URL, keine erfundenen Zahlen, keine
# Leistungen, die nicht angeboten werden (keine Leads zum Kauf, keine KI-Produkte).

# Themen-Cluster: Hub-Seite (Leistung) + Ratgeber, die darauf verlinken.
CLUSTER = [
  dict(id="websites", name="Websites & Webdesign", leistung="website-erstellen-lassen",
       text="Was eine Website kostet, was sie können muss und wie sie Anfragen bringt."),
  dict(id="google", name="Google, SEO & Sichtbarkeit", leistung="seo",
       text="Bei Google, im Unternehmensprofil und in KI-Antworten gefunden werden."),
  dict(id="werbung", name="Google Ads & Social Media", leistung="google-ads",
       text="Bezahlte Werbung planen, Kosten verstehen, den richtigen Kanal wählen."),
  dict(id="leads", name="Leads, Neukunden & Vertrieb", leistung="leadgenerierung",
       text="Anfragen gewinnen, qualifizieren und daraus Aufträge machen."),
  dict(id="ki", name="KI im Marketing", leistung="marketing-beratung",
       text="Wo künstliche Intelligenz KMU heute hilft und worauf du achten musst."),
  dict(id="strategie", name="Strategie & Budget", leistung="online-marketing",
       text="Marketing planen, Budget festlegen, die richtige Reihenfolge finden."),
]

# Zuordnung bestehender Artikel zu Clustern
CLUSTER_ALT = {
  "was-kostet-eine-website": "websites", "website-checkliste-kmu": "websites",
  "google-ads-fuer-kmu": "werbung", "marketing-kalender-2027": "strategie",
  "neukunden-gewinnen-kmu": "leads", "leadgenerierung-anfragen-qualifizieren": "leads",
  "marketingbudget-kmu": "strategie",
}

# Schärfung der Leistungsseiten auf die Ziel-Keywords (überschreibt Felder,
# ergänzt Abschnitte und Fragen).
LEISTUNG_UPDATES = {
  "website-erstellen-lassen": dict(
    title="Website erstellen lassen Schweiz – ab CHF 350 | vertriebsportal.ch",
    desc="Website erstellen lassen in der Schweiz: professionelle KMU-Websites ab CHF 350 einmalig, Landingpages CHF 790. Mobil optimiert, mit Anfrageformular und Google-Grundlagen.",
    sections_add=[
      ("Websites für Schweizer KMU: worauf es ankommt", "Eine Firmenwebsite in der Schweiz muss vor allem drei Dinge leisten: schnell auf dem Handy laden, in wenigen Sekunden zeigen, was du anbietest und wo, und einen einfachen Weg zur Anfrage bieten. Dazu gehören ein vollständiges Impressum, eine Datenschutzerklärung nach dem Schweizer Datenschutzgesetz und Texte in Schweizer Rechtschreibung. Hübsche Effekte sind zweitrangig."),
      ("Welche Website passt zu dir?", "Für den Einstieg reicht oft eine einseitige Website auf Basis einer Branchen-Vorlage. Wenn du mit Werbung gezielt Anfragen gewinnen willst, ist eine Landingpage mit Tracking sinnvoll. Wer viele Leistungen hat oder bei Google zu vielen Begriffen gefunden werden will, braucht eine Firmenwebsite mit mehreren Unterseiten, dafür erhältst du eine Offerte. Was die Varianten kosten, erklärt der Ratgeber <a href=\"/ratgeber/was-kostet-eine-website/\">Was kostet eine Website?</a>"),
    ],
    faq_add=[
      ("Was kostet es, eine Website in der Schweiz erstellen zu lassen?", "Bei uns gibt es eine einseitige Website auf Basis einer Branchen-Vorlage ab CHF 350 einmalig und eine Landingpage für CHF 790, jeweils zzgl. MWST. Grössere Firmenwebsites offerieren wir nach Umfang. Domain und Hosting kommen dazu."),
      ("Bekomme ich eine Website, die bei Google gefunden wird?", "Wir setzen die technischen Grundlagen um: saubere Seitentitel, Beschreibungen, Überschriften und schnelle Ladezeiten. Platzierungen kann niemand garantieren. Für mehr Sichtbarkeit gibt es den SEO-Check."),
      ("Kann ich die Website später selbst ändern?", "Das hängt von der gewählten Lösung ab. Wir besprechen vor der Umsetzung, ob du Inhalte selbst pflegen willst oder ob wir Änderungen für dich übernehmen."),
    ],
  ),
  "online-marketing": dict(
    title="Digitales Marketing Schweiz für KMU | vertriebsportal.ch",
    desc="Digitales Marketing und Online-Marketing für KMU in der Schweiz: Website, Google Ads, Social Media, SEO und Grafik zum Festpreis in CHF. Einzeln, als Paket oder als Kampagne.",
    h1="Digitales Marketing für KMU in der Schweiz",
    sections_add=[
      ("Digitales Marketing, Online-Marketing, Marketingagentur: was ist der Unterschied?", "Die Begriffe meinen im Alltag fast dasselbe: alle Massnahmen, mit denen du online Kunden erreichst, von der Website über Google bis zu Social Media. Eine Marketingagentur setzt diese Massnahmen für dich um. Bei uns bestellst du sie einzeln zum Festpreis oder als Paket, statt nach Stunden abzurechnen."),
      ("Die wichtigsten Kanäle für Schweizer KMU", "<strong>Google-Suche und Google Maps</strong> für Kunden, die aktiv suchen. <strong>Google Ads</strong>, wenn du schnell sichtbar sein willst. <strong>Instagram und Facebook</strong> für Angebote, die von Bildern leben. <strong>E-Mail</strong> für Bestandskunden. Und zunehmend <strong>KI-Antworten</strong>, etwa die Übersicht mit KI in der Google-Suche, die seit März 2025 auch in der Schweiz erscheint. Mehr dazu im Ratgeber <a href=\"/ratgeber/sichtbar-in-ki-suche/\">In KI-Antworten sichtbar werden</a>."),
      ("Für KMU in der ganzen Deutschschweiz und Liechtenstein", "Wir arbeiten per Telefon, Video und über das Kundenportal, ob dein Betrieb in Zürich, St. Gallen, Luzern, Bern, Basel, im Aargau, Thurgau, in Graubünden oder in Liechtenstein ist. Für Kampagnen stellen wir das Einzugsgebiet so ein, wie es zu deinem Geschäft passt."),
    ],
    faq_add=[
      ("Was kostet digitales Marketing für ein KMU?", "Die Einrichtung einzelner Kanäle beginnt bei uns bei CHF 340 (Social Media Ads Setup). Pakete starten bei CHF 1’240, Kampagnen mit fester Laufzeit bei CHF 890. Dazu kommt das Werbebudget, das du direkt an die Plattformen zahlst. Mehr im Ratgeber <a href=\"/ratgeber/marketingagentur-kosten-schweiz/\">Was kostet eine Marketingagentur?</a>"),
      ("Brauche ich eine Marketingagentur oder reicht ein Freelancer?", "Für einzelne, klar umrissene Aufgaben reicht oft eine Person. Sobald Website, Werbung und Tracking zusammenspielen sollen, lohnt sich ein Anbieter, der alles aus einer Hand liefert und dir eine feste Ansprechperson gibt."),
    ],
  ),
  "leadgenerierung": dict(
    title="Leadgenerierung Schweiz: mehr Anfragen für KMU | vertriebsportal.ch",
    desc="Leadgenerierung in der Schweiz: Wir bauen Landingpage, Google Ads, Social Ads, Tracking und Nachfassen für eigene Anfragen. Kampagnen ab CHF 890. Keine gekauften Leads.",
    h1="Leadgenerierung Schweiz: eigene Anfragen statt gekaufter Leads",
    sections_add=[
      ("B2B oder B2C: Leadgenerierung für beide", "Für Privatkunden, etwa bei Handwerk, Garage oder Kosmetik, funktionieren Google Ads und Instagram meist gut, weil Menschen aktiv suchen oder sich von Bildern ansprechen lassen. Im B2B-Bereich, etwa bei Agenturen, Treuhand oder Dienstleistern, sind Suchanzeigen auf konkrete Probleme, eine starke Fachseite und gutes Nachfassen wichtiger. Die Kampagne richten wir nach deiner Zielgruppe aus."),
      ("Leads kaufen oder selbst generieren?", "Wer «Leads Schweiz» sucht, findet viele Anbieter, die Kontakte verkaufen. Das kann funktionieren, hat aber Tücken: Oft erhalten mehrere Firmen dieselben Kontakte, und die Herkunft der Einwilligung ist nicht immer klar. Was du vor einem Kauf prüfen solltest, steht im Ratgeber <a href=\"/ratgeber/leads-kaufen-schweiz/\">Leads kaufen in der Schweiz</a>."),
    ],
    faq_add=[
      ("Was ist Leadgenerierung einfach erklärt?", "Leadgenerierung heisst, Interessenten dazu zu bringen, dir ihre Kontaktdaten zu geben, zum Beispiel über ein Offertformular. Aus diesen Anfragen werden im besten Fall Kunden."),
      ("Funktioniert Leadgenerierung auch im B2B?", "Ja, aber meist mit längeren Entscheidungswegen. Wichtig sind eine klare Fachseite, gezielte Suchanzeigen und ein geordnetes Nachfassen."),
    ],
  ),
  "seo": dict(
    title="SEO für KMU in der Schweiz: bei Google gefunden werden | vertriebsportal.ch",
    sections_add=[
      ("SEO und KI-Suche", "Seit März 2025 zeigt Google auch in der Schweiz bei vielen Fragen eine Übersicht mit KI über den Suchergebnissen. Die Grundlagen bleiben gleich: Inhalte, die Fragen klar beantworten, eine technisch saubere Website und ein gepflegtes Unternehmensprofil. Wie du dabei als Quelle erscheinst, erklärt der Ratgeber <a href=\"/ratgeber/sichtbar-in-ki-suche/\">In KI-Antworten sichtbar werden</a>."),
    ],
    faq_add=[
      ("Was ist lokales SEO?", "Lokales SEO sorgt dafür, dass du bei Suchen mit Ortsbezug gefunden wirst, etwa «Garage Buchs SG». Dazu gehören das Google-Unternehmensprofil, einheitliche Firmendaten im Netz und Inhalte, die deine Region nennen."),
    ],
  ),
  "google-ads": dict(
    faq_add=[
      ("Was kosten Google Ads in der Schweiz?", "Du bezahlst pro Klick, der Preis entsteht in einer Auktion und hängt von Branche, Region und Wettbewerb ab. Ein Mindestbudget gibt es nicht. Wie du dein Budget realistisch planst, erklärt der Ratgeber <a href=\"/ratgeber/google-ads-kosten-schweiz/\">Was kosten Google Ads in der Schweiz?</a>"),
    ],
  ),
}

ARTIKEL_SEO = [
  dict(
    slug="ki-marketing-kmu-schweiz", cluster="ki", icon="i-chat", minutes=8, leistung="marketing-beratung",
    produkte=["marketing-beratung", "content-erstellung", "seo-check"],
    title="KI im Marketing für KMU Schweiz: Praxis-Guide | vertriebsportal.ch",
    desc="Wie Schweizer KMU KI im Marketing sinnvoll nutzen: Texte, Bilder, Übersetzungen, Auswertungen, Chatbots. Mit Grenzen, Datenschutz und Rechtslage Schweiz und EU.",
    h1="KI im Marketing: Was Schweizer KMU 2027 wissen sollten",
    lead="Künstliche Intelligenz spart im Marketing Zeit, ersetzt aber kein Wissen über deine Kunden. Hier steht, wo KI heute wirklich hilft, wo sie scheitert und welche Regeln gelten.",
    kurz="KI hilft KMU vor allem bei Entwürfen für Texte, Übersetzungen, Ideen für Bilder und beim Auswerten von Daten. Fakten, Preise und rechtliche Aussagen musst du immer selbst prüfen, und Kundendaten gehören nur in Werkzeuge mit klarer Datenschutzregelung. In der Schweiz gibt es noch kein eigenes KI-Gesetz, eine Vorlage soll 2027 in die Vernehmlassung gehen.",
    body='''<h2 id="wo-ki-hilft">Wo KI im Marketing heute hilft</h2>
<ul>
<li><strong>Erste Entwürfe:</strong> Anzeigentexte, Social-Media-Beiträge, Produktbeschreibungen oder Newsletter. KI liefert in Sekunden Varianten, die du anpasst und prüfst.</li>
<li><strong>Übersetzungen:</strong> Für KMU in einer mehrsprachigen Schweiz ein echter Gewinn. Eine Fassung auf Französisch oder Italienisch ist schnell erstellt, sollte aber von jemandem mit Sprachgefühl gegengelesen werden.</li>
<li><strong>Ideen und Struktur:</strong> Themen für den Redaktionsplan, Gliederungen für Website-Texte, häufige Kundenfragen sammeln.</li>
<li><strong>Bilder und Grafiken:</strong> Skizzen und Varianten für Social Media. Für deine Website wirken echte Fotos deines Betriebs aber meist glaubwürdiger.</li>
<li><strong>Auswertungen:</strong> Zusammenfassungen von Kampagnenberichten oder Kundenfeedback, damit du schneller siehst, was funktioniert.</li>
</ul>
<h2 id="grenzen">Wo KI an Grenzen stösst</h2>
<p>KI-Werkzeuge erfinden manchmal Fakten, Zahlen oder Quellen, und das klingt dann sehr überzeugend. Preise, Leistungsversprechen, rechtliche Hinweise und Fachaussagen müssen deshalb immer von dir geprüft werden. Ausserdem klingen ungeprüfte KI-Texte schnell austauschbar. Was dich von der Konkurrenz unterscheidet, deine Erfahrung, deine Region, deine Arbeitsweise, muss von dir kommen.</p>
<h2 id="datenschutz">Datenschutz: welche Daten in KI-Werkzeuge dürfen</h2>
<p>Das Schweizer Datenschutzgesetz gilt auch für KI. Gib Namen, Adressen oder Anfragen von Kunden nur in Werkzeuge ein, bei denen klar geregelt ist, was mit den Daten passiert, idealerweise mit einer Geschäftsversion und einem Vertrag zur Datenbearbeitung. Für Texte und Ideen brauchst du keine Kundendaten: Arbeite mit allgemeinen Beschreibungen.</p>
<h2 id="recht">Rechtslage: Schweiz und EU</h2>
<p>In der Schweiz gibt es bisher kein eigenes KI-Gesetz. Der Bundesrat hat beschlossen, die KI-Konvention des Europarats zu ratifizieren und das Recht dafür möglichst sektorbezogen anzupassen. Die Eröffnung der Vernehmlassung ist laut Bundesrat für den Frühling 2027 geplant. Bis dahin gelten die bestehenden Regeln, vor allem Datenschutz und Lauterkeitsrecht.</p>
<p>Wenn du Kunden in der EU ansprichst, kann zusätzlich der EU AI Act relevant sein. Seit dem 2. August 2026 gelten dort Transparenzpflichten, zum Beispiel muss ein KI-Chatbot als solcher erkennbar sein. Bei konkreten Fragen lohnt sich eine rechtliche Beratung.</p>
<h2 id="suche">KI verändert auch die Suche</h2>
<p>Seit März 2025 zeigt Google auch in der Schweiz bei vielen Fragen eine «Übersicht mit KI» über den Suchergebnissen. Für dein Marketing heisst das: Inhalte, die konkrete Fragen klar beantworten, werden wichtiger. Wie du als Quelle in solchen Antworten erscheinst, steht im Ratgeber <a href="/ratgeber/sichtbar-in-ki-suche/">In KI-Antworten sichtbar werden</a>.</p>
<h2 id="start">So startest du mit KI im Marketing</h2>
<ol>
<li>Wähle eine wiederkehrende Aufgabe, etwa Social-Media-Beiträge oder Antworten auf häufige Fragen.</li>
<li>Lege fest, welche Daten in das Werkzeug dürfen und welche nicht.</li>
<li>Prüfe jedes Ergebnis auf Fakten, Tonalität und Rechtschreibung (ss statt ß).</li>
<li>Miss, ob du Zeit sparst und ob die Ergebnisse bei Kunden ankommen.</li>
</ol>
<p>Wenn du lieber zuerst klären willst, welche Kanäle und Werkzeuge für dein Geschäft Sinn ergeben, hilft eine <a href="/produkte/marketing-beratung/">Marketing-Beratung</a>.</p>''',
    faq=[
      ("Darf ich KI-Texte auf meiner Website verwenden?", "Ja. Google bewertet Inhalte nach ihrem Nutzen, nicht danach, wie sie entstanden sind. Wichtig ist, dass die Texte stimmen, hilfreich sind und von dir geprüft wurden."),
      ("Muss ich KI-Inhalte in der Schweiz kennzeichnen?", "Ein Schweizer KI-Gesetz mit Kennzeichnungspflicht gibt es bisher nicht. Wer Kunden in der EU anspricht, sollte die Transparenzpflichten des EU AI Act prüfen, etwa bei Chatbots."),
      ("Ersetzt KI eine Marketingagentur?", "Für einzelne Aufgaben kann KI Zeit sparen. Strategie, Kampagnenaufbau, Tracking und die Verantwortung für das Ergebnis bleiben menschliche Arbeit."),
    ],
  ),
  dict(
    slug="ki-texte-website-google", cluster="ki", icon="i-text", minutes=5, leistung="seo",
    produkte=["seo-check", "content-erstellung", "landingpage"],
    title="KI-Texte auf der Website: Was sagt Google dazu? | vertriebsportal.ch",
    desc="Schaden KI-Texte dem Google-Ranking? Was Google zu KI-Inhalten sagt, wie du KI-Texte für deine KMU-Website richtig einsetzt und welche Fehler du vermeiden solltest.",
    h1="KI-Texte auf der Website: schaden sie bei Google?",
    lead="Kurze Antwort: Nicht, wenn sie hilfreich sind. Entscheidend ist nicht das Werkzeug, sondern ob der Text Besuchern wirklich weiterhilft.",
    kurz="Google bewertet Inhalte nach Qualität und Nutzen, nicht danach, ob ein Mensch oder eine KI sie geschrieben hat. Problematisch sind massenhaft erzeugte Texte ohne Mehrwert, die nur für Suchmaschinen geschrieben werden. KI-Entwürfe, die du mit eigenem Wissen ergänzt und prüfst, sind kein Problem.",
    body='''<h2 id="google">Was Google zu KI-Inhalten sagt</h2>
<p>Google hat klargestellt, dass es bei der Bewertung um die Qualität des Inhalts geht, nicht um die Art der Erstellung. Gegen die Richtlinien verstösst, wer Inhalte in grosser Menge vor allem zur Manipulation von Suchergebnissen erzeugt, egal ob von Hand oder automatisch. Für ein KMU, das seine eigene Website pflegt, ist das selten ein Thema, solange die Texte echten Nutzen bieten.</p>
<h2 id="hilfreich">Was einen Text hilfreich macht</h2>
<ul>
<li><strong>Eigene Erfahrung:</strong> Beispiele aus deinem Alltag, typische Fragen deiner Kunden, Besonderheiten deiner Region.</li>
<li><strong>Konkrete Angaben:</strong> Leistungen, Preise oder Preisrahmen, Ablauf, Einzugsgebiet.</li>
<li><strong>Klare Antworten:</strong> Die wichtigste Information zuerst, dann die Details.</li>
<li><strong>Korrekte Fakten:</strong> Jede Zahl und jede rechtliche Aussage geprüft.</li>
</ul>
<h2 id="vorgehen">So setzt du KI-Texte richtig ein</h2>
<ol>
<li>Gib dem Werkzeug Stichworte zu deinem Angebot, deiner Zielgruppe und deiner Region.</li>
<li>Lass dir einen Entwurf oder eine Gliederung erstellen.</li>
<li>Ergänze Beispiele, Preise und Besonderheiten, die nur du kennst.</li>
<li>Prüfe Fakten, Schweizer Rechtschreibung und Tonalität.</li>
<li>Lies den Text laut: Klingt er nach dir?</li>
</ol>
<h2 id="fehler">Häufige Fehler</h2>
<p>Dutzende fast gleiche Seiten für verschiedene Orte, Texte ohne konkrete Aussagen, erfundene Kundenstimmen oder Zahlen und Texte mit deutscher statt Schweizer Rechtschreibung. Solche Seiten bringen wenig Besucher und schaden dem Vertrauen.</p>
<h2 id="hilfe">Unterstützung</h2>
<p>Wir schreiben Texte für Websites und Social Media zur Freigabe, siehe <a href="/produkte/content-erstellung/">Content-Erstellung</a>, und prüfen bestehende Websites im <a href="/produkte/seo-check/">SEO-Check</a>.</p>''',
    faq=[
      ("Erkennt Google KI-Texte?", "Für das Ranking ist das nicht entscheidend. Google bewertet, ob ein Inhalt hilfreich und vertrauenswürdig ist."),
      ("Wie viel Text braucht eine Seite?", "So viel, wie nötig ist, um die Frage des Besuchers zu beantworten. Künstlich lange Texte bringen keinen Vorteil."),
    ],
  ),
  dict(
    slug="sichtbar-in-ki-suche", cluster="google", icon="i-search", minutes=7, leistung="seo",
    produkte=["seo-check", "landingpage", "marketing-beratung"],
    title="In KI-Antworten sichtbar werden: Google, ChatGPT & Co. | vertriebsportal.ch",
    desc="Wie KMU in der Schweiz in KI-Antworten wie der Google-Übersicht mit KI oder ChatGPT als Quelle erscheinen: Inhalte, Technik, Unternehmensprofil und einheitliche Firmendaten.",
    h1="Wie wird mein Unternehmen in KI-Antworten sichtbar?",
    lead="Immer mehr Menschen stellen ihre Fragen einer KI oder lesen zuerst die KI-Übersicht bei Google. So erhöhst du die Chance, dort als Quelle oder Empfehlung aufzutauchen.",
    kurz="KI-Antworten stützen sich auf Inhalte, die öffentlich, verständlich und vertrauenswürdig sind. Die besten Hebel: klare Antworten auf echte Kundenfragen auf deiner Website, eine technisch saubere Seite, ein gepflegtes Google-Unternehmensprofil, einheitliche Firmendaten im Netz und echte Bewertungen. Garantieren lässt sich eine Nennung nicht.",
    body='''<h2 id="was-ist">Was mit KI-Suche gemeint ist</h2>
<p>Google zeigt seit März 2025 auch in der Schweiz bei vielen Fragen eine «Übersicht mit KI» über den Suchergebnissen, mit Links zu den Quellen. Dazu kommen Assistenten wie ChatGPT, Gemini, Copilot oder Perplexity, die Fragen direkt beantworten. Wer dort genannt oder verlinkt wird, gewinnt Vertrauen und Besucher.</p>
<h2 id="inhalte">1. Inhalte, die Fragen beantworten</h2>
<p>Sammle die Fragen, die Kunden dir am Telefon stellen: Was kostet das? Wie lange dauert es? Kommt ihr auch nach Sargans? Beantworte sie auf deiner Website klar und vollständig, mit der Antwort im ersten Satz. Häufige Fragen am Ende einer Seite sind dafür ideal.</p>
<h2 id="technik">2. Technik, die gelesen werden kann</h2>
<ul>
<li>Wichtige Inhalte als normaler Text auf der Seite, nicht nur in Bildern oder hinter Logins.</li>
<li>Schnelle Ladezeiten und eine saubere Struktur mit Überschriften.</li>
<li>Strukturierte Daten, die Firma, Leistungen und Preise maschinenlesbar beschreiben.</li>
<li>Eine robots.txt, die Suchmaschinen und gewünschte KI-Dienste nicht aussperrt.</li>
</ul>
<h2 id="profil">3. Google-Unternehmensprofil und Firmendaten</h2>
<p>Für Fragen mit Ortsbezug greifen KI-Antworten oft auf das Google-Unternehmensprofil und Verzeichnisse zurück. Halte Name, Adresse, Telefonnummer, Öffnungszeiten und Leistungen überall gleich, auf der Website, im Profil, auf local.ch, search.ch und in Branchenverzeichnissen.</p>
<h2 id="vertrauen">4. Vertrauen von aussen</h2>
<p>Echte Bewertungen, Erwähnungen in lokalen Medien, Mitgliedschaften in Verbänden oder Gewerbevereinen und Links von Partnern zeigen, dass dein Betrieb real und aktiv ist. Kaufe keine Bewertungen und keine Links, das schadet mehr, als es nützt.</p>
<h2 id="messen">5. Was du messen kannst</h2>
<p>Klicks aus der Google-Suche siehst du in der Google Search Console. Ob du in KI-Assistenten genannt wirst, prüfst du am einfachsten selbst: Stelle die Fragen deiner Kunden und schau, welche Anbieter genannt werden. Frag neue Kunden ausserdem, wie sie auf dich gekommen sind.</p>
<h2 id="fazit">Fazit</h2>
<p>Für KI-Suche gelten dieselben Grundlagen wie für gutes SEO, nur noch konsequenter: klare, ehrliche Antworten und konsistente Daten. Wir prüfen deine Website darauf im <a href="/produkte/seo-check/">SEO-Check</a>. Mehr zum Thema im Ratgeber <a href="/ratgeber/google-sichtbarkeit-verbessern/">Google-Sichtbarkeit verbessern</a>.</p>''',
    faq=[
      ("Kann man sich in ChatGPT-Antworten einkaufen?", "In die regulären Antworten nicht. Sichtbarkeit entsteht über öffentlich zugängliche, vertrauenswürdige Inhalte und Erwähnungen."),
      ("Bringt eine llms.txt-Datei etwas?", "Das ist ein vorgeschlagenes Format, um KI-Diensten eine Übersicht der Website zu geben. Es ist kein offizieller Standard, und ob Anbieter es nutzen, ist offen. Es schadet nicht, ersetzt aber keine guten Inhalte."),
      ("Gehen mir durch KI-Antworten Besucher verloren?", "Bei einfachen Wissensfragen manchmal. Wer aber eine Offerte oder einen Termin will, klickt weiterhin auf einen Anbieter. Deshalb sind klare Angebotsseiten wichtiger denn je."),
    ],
  ),
  dict(
    slug="leads-kaufen-schweiz", cluster="leads", icon="i-target", minutes=7, leistung="leadgenerierung",
    produkte=["starter-kampagne", "wachstums-kampagne", "landingpage"],
    title="Leads kaufen in der Schweiz: Worauf du achten musst | vertriebsportal.ch",
    desc="Leads kaufen in der Schweiz: Wie Leadkauf funktioniert, welche Risiken es gibt (Exklusivität, Einwilligung, Datenschutz) und wann eigene Leadgenerierung die bessere Wahl ist.",
    h1="Leads kaufen in der Schweiz: lohnt sich das?",
    lead="Gekaufte Leads versprechen schnelle Kontakte. Bevor du bezahlst, solltest du wissen, woher die Kontakte stammen und wer sie sonst noch bekommt.",
    kurz="Gekaufte Leads können funktionieren, wenn sie exklusiv, aktuell und mit einer nachweisbaren Einwilligung erhoben sind. Häufig werden dieselben Kontakte aber an mehrere Anbieter verkauft. Eigene Anfragen über Website und Werbung kosten Aufbauarbeit, gehören dafür ganz dir. vertriebsportal.ch verkauft keine Leads, sondern baut Kampagnen für eigene Anfragen.",
    body='''<h2 id="was">Was beim Leadkauf passiert</h2>
<p>Ein Leadanbieter sammelt über eigene Websites, Vergleichsportale oder Werbung Kontaktdaten von Interessenten und verkauft sie an Firmen weiter, meist pro Kontakt. Man unterscheidet exklusive Leads, die nur an eine Firma gehen, und geteilte Leads, die mehrere Anbieter gleichzeitig erhalten.</p>
<h2 id="risiken">Die häufigsten Risiken</h2>
<ul>
<li><strong>Geteilte Kontakte:</strong> Der Interessent wird von mehreren Firmen angerufen, und der Preis wird zum einzigen Argument.</li>
<li><strong>Unklare Einwilligung:</strong> Hat die Person zugestimmt, von dir kontaktiert zu werden? Werbung per E-Mail oder SMS ohne Einwilligung ist in der Schweiz nach dem Lauterkeitsrecht grundsätzlich unzulässig.</li>
<li><strong>Datenschutz:</strong> Das Datenschutzgesetz verlangt Transparenz darüber, wer welche Daten zu welchem Zweck bearbeitet.</li>
<li><strong>Veraltete Daten:</strong> Ein Lead, der vor Wochen angefragt hat, hat oft schon entschieden.</li>
</ul>
<h2 id="pruefen">Fragen an jeden Leadanbieter</h2>
<ol>
<li>Werden die Leads exklusiv an mich verkauft oder geteilt?</li>
<li>Über welche Websites und Kanäle werden sie gewonnen?</li>
<li>Wie ist die Einwilligung zur Kontaktaufnahme dokumentiert?</li>
<li>Wie schnell werden Leads nach der Anfrage geliefert?</li>
<li>Gibt es Ersatz oder Gutschrift bei falschen Daten?</li>
<li>Gibt es eine Mindestabnahme oder lange Vertragslaufzeit?</li>
</ol>
<h2 id="alternative">Die Alternative: eigene Leads generieren</h2>
<p>Bei eigener Leadgenerierung kommt die Anfrage direkt über deine Website. Der Interessent kennt deinen Namen, hat dein Angebot gesehen und erwartet deinen Anruf. Dafür braucht es eine Seite mit klarem Angebot, Werbung bei Google oder Meta, Tracking und schnelles Nachfassen. Der Aufbau kostet Zeit und Werbebudget, dafür lernst du mit jeder Kampagne dazu und bist von keinem Händler abhängig.</p>
<h2 id="vergleich">Kurz verglichen</h2>
<div class="tbl-wrap"><table class="cmp"><thead><tr><th scope="col"></th><th scope="col">Gekaufte Leads</th><th scope="col">Eigene Leads</th></tr></thead><tbody>
<tr><th scope="row">Start</th><td>sofort</td><td>nach Aufbau von Seite und Kampagne</td></tr>
<tr><th scope="row">Exklusivität</th><td>je nach Anbieter</td><td>immer</td></tr>
<tr><th scope="row">Kenntnis über dich</th><td>oft keine</td><td>hat dein Angebot gesehen</td></tr>
<tr><th scope="row">Einwilligung</th><td>beim Anbieter prüfen</td><td>direkt bei dir eingeholt</td></tr>
<tr><th scope="row">Lerneffekt</th><td>gering</td><td>wächst mit jeder Kampagne</td></tr>
</tbody></table></div>
<h2 id="start">So startest du</h2>
<p>Mit der <a href="/produkte/starter-kampagne/">Starter-Kampagne</a> testest du eigene Leadgenerierung über 4 Wochen. Wie wir vorgehen, steht unter <a href="/leistungen/leadgenerierung/">Leadgenerierung Schweiz</a>.</p>''',
    faq=[
      ("Verkauft vertriebsportal.ch Leads?", "Nein. Wir bauen Kampagnen, mit denen du eigene Anfragen gewinnst. Die Kontakte kommen direkt zu dir."),
      ("Darf ich gekaufte Kontakte per E-Mail anschreiben?", "Für Werbe-E-Mails braucht es in der Schweiz grundsätzlich eine Einwilligung des Empfängers. Lass dir vom Anbieter zeigen, wie diese eingeholt wurde, und hol im Zweifel rechtlichen Rat ein."),
    ],
  ),
  dict(
    slug="google-ads-kosten-schweiz", cluster="werbung", icon="i-target", minutes=6, leistung="google-ads",
    produkte=["google-ads-setup", "landingpage", "wachstums-kampagne"],
    title="Was kosten Google Ads in der Schweiz? | vertriebsportal.ch",
    desc="Was kosten Google Ads in der Schweiz? So entstehen Klickpreise, wie du dein Budget planst, was Einrichtung und Betreuung kosten und wie du die Kosten pro Anfrage senkst.",
    h1="Was kosten Google Ads in der Schweiz?",
    lead="Bei Google Ads gibt es keinen Listenpreis. Was ein Klick kostet, entscheidet eine Auktion. So planst du trotzdem ein realistisches Budget.",
    kurz="Google Ads kosten drei Dinge: das Werbebudget, das du direkt an Google zahlst, die Einrichtung der Kampagne und allenfalls laufende Betreuung. Den Klickpreis bestimmt eine Auktion, abhängig von Branche, Region, Wettbewerb und Qualität deiner Anzeige. Ein Mindestbudget gibt es nicht, du legst ein Tagesbudget fest.",
    body='''<h2 id="bestandteile">Die drei Kostenblöcke</h2>
<ul>
<li><strong>Werbebudget:</strong> Das Geld für Klicks, direkt an Google bezahlt. Du bestimmst es selbst und kannst es jederzeit ändern.</li>
<li><strong>Einrichtung:</strong> Keyword-Recherche, Kampagnenstruktur, Anzeigentexte und Tracking. Bei uns kostet das <a href="/produkte/google-ads-setup/">Google Ads Setup</a> CHF 390 pauschal.</li>
<li><strong>Betreuung:</strong> Laufende Optimierung von Suchbegriffen, Geboten und Anzeigen, zum Beispiel in einer Kampagne mit fester Laufzeit.</li>
</ul>
<h2 id="klickpreis">Wie der Klickpreis entsteht</h2>
<p>Jedes Mal, wenn jemand sucht, findet eine Auktion statt. Google berücksichtigt dein Gebot und die Qualität deiner Anzeige und Zielseite. Wer relevanter ist, kann mit tieferem Gebot vor einem Mitbewerber erscheinen. In umkämpften Branchen und Städten sind Klicks teurer als in Nischen oder ländlichen Regionen. Den aktuellen Preisbereich für deine Suchbegriffe zeigt der Keyword-Planer im Google-Ads-Konto.</p>
<h2 id="rechnen">Budget vom Ziel aus rechnen</h2>
<p>Ein Rechenbeispiel mit angenommenen Werten: Kostet ein Klick CHF 2 und wird jeder zwanzigste Besucher zur Anfrage, kostet eine Anfrage CHF 40. Wenn jede vierte Anfrage zum Auftrag wird, kostet ein Auftrag CHF 160 an Werbung. Ob sich das lohnt, hängt von deinem Auftragswert ab. Deine echten Werte kennst du nach den ersten Wochen mit Tracking.</p>
<h2 id="senken">Kosten pro Anfrage senken</h2>
<ol>
<li>Ausschluss-Keywords pflegen, damit du nicht für unpassende Suchen bezahlst.</li>
<li>Anzeigen nur dort zeigen, wo du arbeitest, und zu Zeiten, in denen du erreichbar bist.</li>
<li>Eine Zielseite mit genau dem Angebot der Anzeige und einem einfachen Formular.</li>
<li>Schnell auf Anfragen reagieren, damit aus Klicks Aufträge werden.</li>
</ol>
<h2 id="fazit">Fazit</h2>
<p>Ein kleines Budget genügt, um zu testen, wenn Kampagne und Zielseite stimmen. Plane zuerst ein Budget, das du einige Wochen tragen kannst, und entscheide dann anhand der gemessenen Kosten pro Anfrage. Grundlagen zum Aufbau stehen im Ratgeber <a href="/ratgeber/google-ads-fuer-kmu/">Google Ads für KMU</a>.</p>''',
    faq=[
      ("Gibt es ein Mindestbudget für Google Ads?", "Nein. Du legst ein Tagesbudget fest. Ein sehr kleines Budget liefert aber nur wenige Daten, daher dauert es länger, bis du sinnvoll optimieren kannst."),
      ("Kann ich in CHF abrechnen?", "Ja, das Google-Ads-Konto kann in Schweizer Franken geführt werden."),
    ],
  ),
  dict(
    slug="google-ads-oder-meta-ads", cluster="werbung", icon="i-social", minutes=5, leistung="social-media-werbung",
    produkte=["google-ads-setup", "social-media-ads-setup", "paket-sichtbar"],
    title="Google Ads oder Meta Ads? Der richtige Kanal für KMU | vertriebsportal.ch",
    desc="Google Ads oder Meta Ads (Facebook und Instagram)? Wann sich welcher Kanal für Schweizer KMU lohnt, mit Beispielen nach Branche und einer einfachen Entscheidungshilfe.",
    h1="Google Ads oder Meta Ads: welcher Kanal passt zu meinem Geschäft?",
    lead="Google erreicht Menschen, die bereits suchen. Instagram und Facebook erreichen Menschen, die noch nicht wissen, dass sie dich brauchen. Beides hat seinen Platz.",
    kurz="Google Ads eignen sich, wenn Kunden aktiv nach deiner Leistung suchen, etwa bei Reparaturen, Handwerk oder Garage. Meta Ads auf Instagram und Facebook eignen sich, wenn dein Angebot von Bildern lebt oder Bedarf erst geweckt werden muss, etwa bei Coiffeur, Kosmetik, Café oder Occasionen. Viele KMU starten mit einem Kanal und ergänzen später den zweiten.",
    body='''<h2 id="unterschied">Der Grundunterschied</h2>
<p><strong>Google Ads</strong> erscheinen bei Suchanfragen. Wer «Elektriker Rapperswil» eingibt, hat ein konkretes Bedürfnis. <strong>Meta Ads</strong> erscheinen im Feed und in Stories. Sie sprechen Menschen nach Region, Alter und Interessen an, bevor diese aktiv suchen.</p>
<h2 id="branchen">Was nach Branche oft passt</h2>
<div class="tbl-wrap"><table class="cmp"><thead><tr><th scope="col">Branche</th><th scope="col">Oft stärker</th><th scope="col">Warum</th></tr></thead><tbody>
<tr><th scope="row">Handwerk, Malerbetrieb</th><td>Google Ads</td><td>Bedarf entsteht konkret, Kunden suchen nach Leistung und Ort</td></tr>
<tr><th scope="row">Autogarage</th><td>Google Ads</td><td>Service, Reparatur und Reifenwechsel werden gesucht</td></tr>
<tr><th scope="row">Autohandel</th><td>beide</td><td>Suche nach Modellen, Bilder wecken Interesse</td></tr>
<tr><th scope="row">Coiffeur, Kosmetik</th><td>Meta Ads</td><td>visuelles Angebot, lokale Zielgruppe</td></tr>
<tr><th scope="row">Café, Gastronomie</th><td>Meta Ads</td><td>Stimmung und Angebot über Bilder</td></tr>
<tr><th scope="row">B2B-Dienstleister</th><td>Google Ads</td><td>Entscheider suchen nach Lösungen für konkrete Probleme</td></tr>
</tbody></table></div>
<p class="note">Das sind Erfahrungswerte, keine Regeln. Deine Region und dein Angebot können anders funktionieren.</p>
<h2 id="entscheiden">Drei Fragen zur Entscheidung</h2>
<ol>
<li>Suchen Kunden aktiv nach dem, was du anbietest? Dann zuerst Google.</li>
<li>Lässt sich dein Angebot gut in einem Bild oder kurzen Video zeigen? Dann Meta prüfen.</li>
<li>Hast du Material für regelmässige Beiträge und Anzeigen? Meta braucht mehr frische Inhalte.</li>
</ol>
<h2 id="beides">Beide Kanäle kombinieren</h2>
<p>Mit beiden Kanälen erreichst du suchende und noch nicht suchende Kunden. Das Paket <a href="/produkte/paket-sichtbar/">«Sichtbar in der Region»</a> enthält deshalb beide Setups zusammen mit Website und Grafiken. Ausführlich zu Social Media: <a href="/leistungen/social-media-werbung/">Social Media Werbung</a>.</p>''',
    faq=[
      ("Was ist günstiger, Google oder Meta?", "Pauschal lässt sich das nicht sagen. Entscheidend ist, was eine Anfrage oder ein Auftrag kostet, und das misst du erst mit Tracking."),
      ("Kann ich mit beiden gleichzeitig starten?", "Ja, wenn dein Budget für beide reicht. Sonst ist es sinnvoller, mit einem Kanal zu starten, Erfahrungen zu sammeln und dann zu erweitern."),
    ],
  ),
  dict(
    slug="marketingagentur-kosten-schweiz", cluster="strategie", icon="i-tag", minutes=6, leistung="online-marketing",
    produkte=["paket-online-start", "paket-sichtbar", "marketing-beratung"],
    title="Was kostet eine Marketingagentur in der Schweiz? | vertriebsportal.ch",
    desc="Was kostet eine Marketingagentur in der Schweiz? Abrechnungsmodelle (Stunden, Pauschale, Retainer), Kostentreiber, Warnsignale bei Angeboten und wie du Offerten vergleichst.",
    h1="Was kostet eine Marketingagentur in der Schweiz?",
    lead="Agenturpreise sind schwer zu vergleichen, weil jede anders abrechnet. Mit diesen Punkten verstehst du Offerten besser und erkennst, was wirklich enthalten ist.",
    kurz="Die Kosten hängen vom Abrechnungsmodell und vom Umfang ab: Stundensätze, Pauschalen pro Leistung, monatliche Retainer oder Kampagnen mit fester Laufzeit. Werbebudgets kommen immer dazu. Vergleiche Offerten nach Leistungsumfang, Laufzeit, Eigentum an Konten und Daten sowie den Kosten für Änderungen, nicht nur nach dem Gesamtpreis.",
    body='''<h2 id="modelle">Die üblichen Abrechnungsmodelle</h2>
<ul>
<li><strong>Nach Stunden:</strong> flexibel, aber das Total ist vorab schwer abzuschätzen.</li>
<li><strong>Pauschale pro Leistung:</strong> fester Preis für einen klar beschriebenen Umfang, zum Beispiel eine Website oder ein Kampagnen-Setup.</li>
<li><strong>Monatlicher Retainer:</strong> ein fixer Betrag für laufende Betreuung, oft mit Mindestlaufzeit.</li>
<li><strong>Kampagne mit fester Laufzeit:</strong> fester Preis für einen Zeitraum, danach entscheidest du neu.</li>
<li><strong>Erfolgsabhängig:</strong> Bezahlung pro Lead oder Verkauf. Klingt fair, prüfe aber genau, wie «Erfolg» definiert und gemessen wird.</li>
</ul>
<h2 id="treiber">Was den Preis bestimmt</h2>
<p>Umfang und Anzahl Seiten, eigene Gestaltung oder Vorlage, Texte und Fotos, Anzahl der Werbekanäle, Häufigkeit von Auswertungen und wie viel Abstimmung nötig ist. Ein klares Briefing spart auf beiden Seiten Zeit und Geld.</p>
<h2 id="warnsignale">Warnsignale in Offerten</h2>
<ul>
<li>Garantierte Platzierungen bei Google oder eine garantierte Anzahl Anfragen.</li>
<li>Werbekonten, Domain oder Website laufen auf den Namen der Agentur statt auf deinen.</li>
<li>Lange Mindestlaufzeiten ohne klaren Leistungsumfang.</li>
<li>Werbebudget und Agenturhonorar sind nicht getrennt ausgewiesen.</li>
</ul>
<h2 id="vergleichen">Offerten richtig vergleichen</h2>
<ol>
<li>Was genau ist enthalten, und was kostet extra?</li>
<li>Wie viele Korrekturrunden sind dabei?</li>
<li>Wem gehören Konten, Daten und Dateien?</li>
<li>Wie lange läuft der Vertrag, wie kündige ich?</li>
<li>Wie wird berichtet, und welche Kennzahlen siehst du?</li>
</ol>
<h2 id="festpreise">Unser Ansatz: Festpreise online</h2>
<p>Bei vertriebsportal.ch stehen die Preise der häufigsten Leistungen öffentlich im <a href="/produkte/">Produktkatalog</a>, zum Beispiel Website-Start ab CHF 350, Google Ads Setup CHF 390 oder Pakete ab CHF 1’240, jeweils zzgl. MWST. Werbebudgets zahlst du direkt an die Plattform, Konten laufen auf deinen Namen. Für grössere Vorhaben gibt es eine Offerte.</p>''',
    faq=[
      ("Ist eine günstige Agentur schlechter?", "Nicht unbedingt. Entscheidend ist, ob der Umfang zu deinem Bedarf passt und klar beschrieben ist."),
      ("Sollte ich auf Erfolgsbasis arbeiten?", "Das kann passen, wenn Messung und Definition von Erfolg klar und für dich nachvollziehbar sind. Prüfe ausserdem, wem die gewonnenen Kontakte gehören."),
    ],
  ),
  dict(
    slug="digitale-marketingstrategie-kmu", cluster="strategie", icon="i-chart", minutes=7, leistung="online-marketing",
    produkte=["marketing-beratung", "paket-sichtbar", "starter-kampagne"],
    title="Digitale Marketingstrategie für KMU in 6 Schritten | vertriebsportal.ch",
    desc="Digitale Marketingstrategie für KMU in der Schweiz: Ziel, Zielgruppe, Angebot, Kanäle, Budget und Messung in sechs Schritten, mit Vorlage für die ersten 90 Tage.",
    h1="Digitale Marketingstrategie für KMU: in 6 Schritten zum Plan",
    lead="Eine Marketingstrategie muss kein 40-seitiges Dokument sein. Für ein KMU reicht eine Seite mit klaren Antworten auf sechs Fragen.",
    kurz="Eine digitale Marketingstrategie beantwortet sechs Fragen: Was willst du erreichen? Wen willst du erreichen? Mit welchem Angebot? Über welche Kanäle? Mit welchem Budget? Und wie misst du den Erfolg? Starte mit einem Kanal, miss einige Wochen und baue aus, was funktioniert.",
    body='''<h2 id="ziel">1. Ziel festlegen</h2>
<p>Formuliere ein messbares Ziel, zum Beispiel «zehn Offertanfragen pro Monat für Badsanierungen in der Region» statt «mehr Sichtbarkeit». Ein klares Ziel macht alle späteren Entscheidungen einfacher.</p>
<h2 id="zielgruppe">2. Zielgruppe beschreiben</h2>
<p>Wer sind deine besten Kunden? Privatpersonen oder Firmen, welche Region, welches Anliegen? Beschreibe zwei oder drei typische Kunden mit ihren Fragen und Sorgen.</p>
<h2 id="angebot">3. Angebot schärfen</h2>
<p>Warum sollte jemand dich wählen? Schnelle Termine, Festpreise, Spezialisierung, Erfahrung in der Region? Ein klares Angebot ist wichtiger als jeder Kanal.</p>
<h2 id="kanaele">4. Kanäle wählen</h2>
<p>Die Grundlage ist fast immer eine gute Website mit Anfrageformular und ein gepflegtes Google-Unternehmensprofil. Dann folgt der Kanal, auf dem deine Kunden suchen oder sich aufhalten, siehe <a href="/ratgeber/google-ads-oder-meta-ads/">Google Ads oder Meta Ads</a>.</p>
<h2 id="budget">5. Budget planen</h2>
<p>Trenne einmalige Kosten, laufende Kosten und Werbebudget. Wie du rückwärts vom Ziel rechnest, steht im Ratgeber <a href="/ratgeber/marketingbudget-kmu/">Marketingbudget für KMU</a>.</p>
<h2 id="messen">6. Messen und anpassen</h2>
<p>Lege fest, welche Zahlen du monatlich anschaust: Anfragen, Kosten pro Anfrage, Aufträge. Miss mit Conversion-Tracking und frag jeden Neukunden, wie er dich gefunden hat.</p>
<h2 id="90-tage">Plan für die ersten 90 Tage</h2>
<ul>
<li><strong>Monat 1:</strong> Website und Unternehmensprofil auf Stand bringen, Tracking einrichten.</li>
<li><strong>Monat 2:</strong> Einen Werbekanal starten, Anfragen sauber erfassen und schnell beantworten.</li>
<li><strong>Monat 3:</strong> Auswerten, was funktioniert, Budget umschichten, nächsten Kanal planen.</li>
</ul>
<p>Saisonale Spitzen für 2027 findest du im <a href="/ratgeber/marketing-kalender-2027/">Marketing-Kalender 2027</a>.</p>''',
    faq=[
      ("Wie oft sollte ich die Strategie anpassen?", "Ein kurzer Blick monatlich auf die Zahlen und eine grössere Überprüfung pro Quartal reichen für die meisten KMU."),
      ("Brauche ich dafür eine Agentur?", "Nicht zwingend. Eine Beratung kann helfen, Prioritäten zu setzen. Die Umsetzung kannst du danach selbst übernehmen oder einzelne Teile vergeben."),
    ],
  ),
  dict(
    slug="google-sichtbarkeit-verbessern", cluster="google", icon="i-search", minutes=7, leistung="seo",
    produkte=["seo-check", "website-start", "landingpage"],
    title="Google-Sichtbarkeit verbessern: 10 Massnahmen für KMU | vertriebsportal.ch",
    desc="Google-Sichtbarkeit verbessern: zehn Massnahmen für Schweizer KMU, vom Google-Unternehmensprofil über lokales SEO und Ladezeit bis zu Bewertungen und Search Console.",
    h1="Wie verbessere ich meine Sichtbarkeit bei Google?",
    lead="Die meisten KMU verschenken Sichtbarkeit bei Google mit Kleinigkeiten. Diese zehn Massnahmen bringen am meisten, und vieles davon kannst du selbst umsetzen.",
    kurz="Am meisten bringen ein vollständiges Google-Unternehmensprofil, eine schnelle mobile Website mit einer eigenen Seite pro Hauptleistung, klare Seitentitel mit Leistung und Ort, echte Bewertungen und einheitliche Firmendaten im Netz. Mit der Google Search Console siehst du, wofür du gefunden wirst.",
    body='''<h2 id="profil">1. Google-Unternehmensprofil vervollständigen</h2>
<p>Kategorie, Leistungen, Öffnungszeiten, Fotos, Website-Link und Beschreibung. Das Profil erscheint bei Suchen mit Ortsbezug und in Google Maps oft vor allen anderen Ergebnissen.</p>
<h2 id="bewertungen">2. Bewertungen aktiv sammeln und beantworten</h2>
<p>Bitte zufriedene Kunden nach dem Auftrag um eine Bewertung und antworte auf jede, auch auf kritische. Kaufe niemals Bewertungen.</p>
<h2 id="nap">3. Firmendaten überall gleich</h2>
<p>Name, Adresse und Telefonnummer müssen auf Website, Profil und in Verzeichnissen wie local.ch und search.ch identisch sein.</p>
<h2 id="seiten">4. Eine Seite pro Hauptleistung</h2>
<p>Wer «Fassade streichen» sucht, soll auf einer Seite landen, die genau das erklärt. Eine einzige Seite für alles wird zu weniger Begriffen gefunden.</p>
<h2 id="titel">5. Seitentitel mit Leistung und Ort</h2>
<p>Ein Titel wie «Malerbetrieb in Buchs SG – Innen- und Fassadenarbeiten» sagt Google und Suchenden sofort, worum es geht.</p>
<h2 id="mobil">6. Schnell und mobil</h2>
<p>Die meisten Suchen kommen vom Handy. Grosse Bilder komprimieren, unnötige Plugins entfernen, die Ladezeit mit PageSpeed Insights prüfen.</p>
<h2 id="fragen">7. Kundenfragen beantworten</h2>
<p>Häufige Fragen mit klaren Antworten helfen Besuchern, Google und den KI-Übersichten. Mehr dazu: <a href="/ratgeber/sichtbar-in-ki-suche/">In KI-Antworten sichtbar werden</a>.</p>
<h2 id="links">8. Gute Erwähnungen von aussen</h2>
<p>Gewerbeverein, Lieferanten, lokale Medien, Partnerbetriebe. Ein paar echte Links aus der Region wiegen mehr als viele gekaufte.</p>
<h2 id="search-console">9. Google Search Console einrichten</h2>
<p>Kostenlos und unverzichtbar: Du siehst, bei welchen Suchbegriffen deine Website erscheint, wie oft sie geklickt wird und ob es technische Probleme gibt.</p>
<h2 id="dranbleiben">10. Regelmässig dranbleiben</h2>
<p>SEO wirkt über Monate. Ein neuer Ratgeberbeitrag oder eine aktualisierte Leistungsseite pro Monat bringt mehr als eine grosse Aktion pro Jahr.</p>
<p>Wenn du wissen willst, wo deine Website steht, prüfen wir sie im <a href="/produkte/seo-check/">SEO-Check</a>. Mehr zur Leistung unter <a href="/leistungen/seo/">SEO für KMU</a>.</p>''',
    faq=[
      ("Wie lange dauert es, bis SEO wirkt?", "Erste Effekte sind oft nach einigen Wochen sichtbar, deutliche Verbesserungen dauern meist Monate. Garantieren lässt sich eine Platzierung nicht."),
      ("Ist das Google-Unternehmensprofil kostenlos?", "Ja. Du brauchst ein Google-Konto und musst das Unternehmen bestätigen."),
    ],
  ),
  dict(
    slug="vertrieb-digitalisieren-kmu", cluster="leads", icon="i-chart", minutes=6, leistung="leadgenerierung",
    produkte=["wachstums-kampagne", "landingpage", "marketing-beratung"],
    title="Vertrieb digitalisieren: Leitfaden für KMU | vertriebsportal.ch",
    desc="Vertrieb digitalisieren als KMU: Anfragen zentral erfassen, schneller antworten, Offerten standardisieren, automatisch nachfassen und messen. In fünf Schritten.",
    h1="Wie digitalisiere ich meinen Vertrieb?",
    lead="Digitaler Vertrieb heisst nicht, teure Software einzuführen. Es heisst, dass keine Anfrage verloren geht und jeder Interessent schnell eine Antwort bekommt.",
    kurz="Den Vertrieb digitalisierst du in fünf Schritten: alle Anfragen an einem Ort sammeln, schneller antworten, Offerten standardisieren, automatisch nachfassen und messen, woher Aufträge kommen. Für viele KMU reichen dafür eine gute Website, ein einfaches CRM oder eine geteilte Liste und vorbereitete E-Mails.",
    body='''<h2 id="sammeln">1. Alle Anfragen an einem Ort</h2>
<p>Anfragen kommen per Telefon, E-Mail, Formular, WhatsApp und Social Media. Halte jede Anfrage an einem Ort fest, in einem CRM oder für den Anfang in einer geteilten Tabelle, mit Datum, Quelle, Bedarf und Status.</p>
<h2 id="antworten">2. Schneller antworten</h2>
<p>Wer zuerst antwortet, hat einen Vorteil. Lege fest, bis wann jede Anfrage beantwortet wird, und bereite Antworten auf häufige Fragen vor.</p>
<h2 id="offerten">3. Offerten standardisieren</h2>
<p>Vorlagen mit Bausteinen für deine häufigsten Leistungen sparen Zeit und sehen professionell aus. Ein klarer Preisrahmen auf der Website reduziert Anfragen, die preislich nicht passen.</p>
<h2 id="nachfassen">4. Automatisch nachfassen</h2>
<p>Viele Offerten verlaufen im Sand, weil niemand nachfragt. Eine vorbereitete E-Mail-Folge nach einer Anfrage oder Offerte erinnert freundlich und bietet einen Termin an. Diesen E-Mail-Funnel richten wir in der <a href="/produkte/wachstums-kampagne/">Wachstums-Kampagne</a> ein.</p>
<h2 id="messen">5. Messen, woher Aufträge kommen</h2>
<p>Erfasse bei jedem Auftrag die Quelle. So siehst du, welcher Kanal sich lohnt, und kannst dein Marketing gezielt ausbauen.</p>
<h2 id="werkzeuge">Welche Werkzeuge brauche ich?</h2>
<p>Für den Start genügen eine Website mit Formular, ein gemeinsames Postfach und eine Liste oder ein einfaches CRM. Achte bei Software auf Datenschutz und Serverstandort. Wichtiger als das Werkzeug ist, dass alle im Team es nutzen.</p>
<p>Mehr dazu, wie Marketing und Vertrieb zusammenspielen: <a href="/leistungen/leadgenerierung/">Leadgenerierung Schweiz</a> und <a href="/ratgeber/leadgenerierung-anfragen-qualifizieren/">Anfragen qualifizieren</a>.</p>''',
    faq=[
      ("Brauche ich ein CRM?", "Ab einigen Anfragen pro Woche oder mehreren Personen im Verkauf lohnt sich ein CRM. Für den Anfang reicht eine sauber geführte Liste."),
      ("Was ist der wichtigste erste Schritt?", "Alle Anfragen an einem Ort zu erfassen. Erst dann siehst du, wo Anfragen verloren gehen."),
    ],
  ),
  dict(
    slug="handwerker-mehr-auftraege", cluster="leads", icon="i-tool", minutes=6, leistung="leadgenerierung",
    produkte=["website-start", "google-ads-setup", "paket-sichtbar"],
    title="Mehr Aufträge als Handwerker: 8 Tipps für die Schweiz | vertriebsportal.ch",
    desc="Wie gewinnen Handwerksbetriebe in der Schweiz mehr Aufträge? Website mit Offertformular, Google-Profil, Referenzfotos, Google Ads und Empfehlungen. Acht praxisnahe Tipps.",
    h1="Wie gewinnen Handwerker mehr Aufträge?",
    lead="Ob Schreinerei, Malerbetrieb, Elektriker oder Sanitär: Wer online schnell zeigt, was er kann und wie man ihn erreicht, bekommt mehr Anfragen.",
    kurz="Handwerksbetriebe gewinnen mehr Aufträge mit einer mobilen Website mit Offertformular und Referenzfotos, einem gepflegten Google-Unternehmensprofil mit Bewertungen, Google Ads auf die wichtigsten Leistungen in der Region und systematisch erfragten Empfehlungen. Entscheidend ist ausserdem, Anfragen schnell zu beantworten.",
    body='''<h2 id="website">1. Website mit Offertformular</h2>
<p>Kunden wollen in wenigen Sekunden wissen: Macht ihr das? Kommt ihr zu mir? Wie frage ich an? Ein Formular, in dem Kunden Fotos und Masse mitschicken können, spart Besichtigungen.</p>
<h2 id="referenzen">2. Echte Referenzfotos</h2>
<p>Vorher-nachher-Bilder deiner Arbeit überzeugen mehr als jeder Text. Fotografiere jede abgeschlossene Baustelle, mit Einverständnis des Kunden.</p>
<h2 id="profil">3. Google-Unternehmensprofil</h2>
<p>Bei Suchen wie «Schreiner in der Nähe» erscheint das Profil oft ganz oben. Kategorie, Leistungen, Einzugsgebiet und Fotos vollständig ausfüllen.</p>
<h2 id="bewertungen">4. Bewertungen nach jedem Auftrag</h2>
<p>Schick nach der Schlussrechnung einen kurzen Link zur Bewertung. Viele zufriedene Kunden schreiben gern etwas, wenn man sie fragt.</p>
<h2 id="ads">5. Google Ads für dringende Leistungen</h2>
<p>Bei Wasserschäden, Reparaturen oder kurzfristigen Arbeiten suchen Kunden sofort. Anzeigen auf diese Leistungen in deinem Einzugsgebiet bringen Anfragen, wenn der Bedarf da ist. Mehr dazu: <a href="/ratgeber/google-ads-kosten-schweiz/">Was kosten Google Ads?</a></p>
<h2 id="empfehlungen">6. Empfehlungen und Partner</h2>
<p>Architekten, Liegenschaftsverwaltungen, andere Handwerker und Baustoffhändler empfehlen gern zuverlässige Betriebe. Pflege diese Kontakte aktiv.</p>
<h2 id="saison">7. Saison nutzen</h2>
<p>Fassaden im Frühling, Gartenbau ab März, Heizungsthemen im Herbst. Plane Werbung vor der Saison, nicht mittendrin. Siehe <a href="/ratgeber/marketing-kalender-2027/">Marketing-Kalender 2027</a>.</p>
<h2 id="schnell">8. Schnell reagieren</h2>
<p>Viele Kunden fragen bei mehreren Betrieben an. Wer am selben Tag antwortet, hat die besten Chancen.</p>
<p>Passende Website-Vorlagen und Pakete findest du auf der Seite <a href="/branchen/handwerk/">Marketing für Handwerker</a> und für Maler unter <a href="/branchen/malerbetrieb/">Malerbetriebe</a>.</p>''',
    faq=[
      ("Lohnt sich Social Media für Handwerker?", "Als Ergänzung ja, etwa für Referenzbilder und Mitarbeitergewinnung. Für Aufträge sind Google-Profil und Google-Suche meist wichtiger."),
      ("Was kostet eine Website für Handwerker?", "Bei uns gibt es eine einseitige Website auf Basis der Handwerks-Vorlage ab CHF 350 einmalig, zzgl. MWST. Domain und Hosting kommen dazu."),
    ],
  ),
]

GLOSSAR = [
  ("A/B-Test", "Zwei Varianten einer Anzeige oder Seite werden gleichzeitig getestet, um zu sehen, welche besser funktioniert."),
  ("Backlink", "Ein Link von einer anderen Website auf deine. Gute, thematisch passende Links stärken die Sichtbarkeit bei Google."),
  ("B2B / B2C", "Business-to-Business: Verkauf an Firmen. Business-to-Consumer: Verkauf an Privatpersonen."),
  ("Call-to-Action (CTA)", "Eine klare Handlungsaufforderung wie «Offerte anfragen» oder «Jetzt bestellen», meist als Button."),
  ("Conversion", "Eine gewünschte Handlung eines Besuchers, zum Beispiel eine Anfrage, ein Anruf oder ein Kauf."),
  ("Conversion-Rate", "Anteil der Besucher, die eine Conversion auslösen. 100 Besucher und 3 Anfragen ergeben 3%."),
  ("Conversion-Tracking", "Technische Messung, welche Anzeige, welcher Kanal oder welches Keyword zu einer Conversion geführt hat."),
  ("Core Web Vitals", "Kennzahlen von Google zu Ladezeit, Reaktionsgeschwindigkeit und Layout-Stabilität einer Website."),
  ("CPC (Cost per Click)", "Kosten pro Klick auf eine Anzeige. Bei Google Ads entsteht der Preis in einer Auktion."),
  ("CPL (Cost per Lead)", "Kosten pro Anfrage: Werbekosten geteilt durch die Anzahl gewonnener Leads."),
  ("CRM", "Customer-Relationship-Management: Software oder System, in dem Kontakte, Anfragen und Offerten verwaltet werden."),
  ("CTR (Click-Through-Rate)", "Klickrate: Anteil der Personen, die eine Anzeige oder ein Suchergebnis sehen und anklicken."),
  ("E-Mail-Funnel", "Eine vorbereitete Abfolge von E-Mails, die Interessenten nach einer Anfrage automatisch erhalten."),
  ("Google-Unternehmensprofil", "Kostenloser Eintrag bei Google mit Adresse, Öffnungszeiten, Fotos und Bewertungen, sichtbar in Suche und Maps."),
  ("Keyword", "Ein Suchbegriff, den Menschen bei Google eingeben, zum Beispiel «Website erstellen lassen Schweiz»."),
  ("KI-Übersicht", "Bei Google «Übersicht mit KI»: eine KI-generierte Zusammenfassung über den Suchergebnissen, mit Links zu Quellen."),
  ("Landingpage", "Eine Seite mit einem einzigen Ziel, meist eine Anfrage oder ein Kauf, oft als Ziel von Werbung."),
  ("Lead", "Ein Interessent, der seine Kontaktdaten hinterlässt, etwa über ein Formular."),
  ("Leadgenerierung", "Alle Massnahmen, mit denen Interessenten gewonnen werden: Website, Werbung, Tracking, Formular und Nachfassen."),
  ("Lokales SEO", "Optimierung für Suchen mit Ortsbezug, etwa über das Unternehmensprofil und regionale Inhalte."),
  ("Meta Ads", "Werbung auf Facebook und Instagram, verwaltet im Meta-Werbekonto."),
  ("Meta Description", "Kurzbeschreibung einer Seite, die oft als Text unter dem Titel in den Suchergebnissen erscheint."),
  ("Qualifizierter Lead", "Ein Lead, der zu deinem Angebot passt: richtige Region, echter Bedarf, realistischer Zeitpunkt."),
  ("Retargeting", "Anzeigen für Personen, die deine Website schon besucht haben. Erfordert in der Regel eine Einwilligung der Besucher."),
  ("ROAS", "Return on Ad Spend: Umsatz geteilt durch Werbekosten."),
  ("SEA", "Search Engine Advertising: bezahlte Anzeigen in Suchmaschinen, etwa Google Ads."),
  ("SEO", "Search Engine Optimization: Massnahmen, damit eine Website in den unbezahlten Suchergebnissen besser gefunden wird."),
  ("Search Console", "Kostenloses Werkzeug von Google, das zeigt, bei welchen Suchen eine Website erscheint und wie oft sie geklickt wird."),
  ("Strukturierte Daten", "Maschinenlesbare Angaben im Code einer Seite, die Firma, Leistungen oder Preise beschreiben."),
  ("UTM-Parameter", "Zusätze an Links, mit denen sich messen lässt, aus welcher Kampagne ein Besucher kommt."),
]
