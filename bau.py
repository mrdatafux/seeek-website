# Erzeugt die statischen Seiten für app.seeek-automation.de (DE/EN) mit gemeinsamem Kopf und Fuß.
import os, sys
ZIEL = sys.argv[1] if len(sys.argv) > 1 else "."
P = lambda t: f'<span class="platzhalter">[{t}]</span>'

FIRMA = "SeeeK-Automation UG (haftungsbeschränkt)"
ADR = "Poeler Str. 41<br>23970 Wismar<br>Deutschland"
STAND = "30. Dezember 2026"

def seite(pfad, lang, titel, inhalt):
    """Schreibt eine HTML-Seite mit Kopf, Navigation und Fuß in der jeweiligen Sprache."""
    tiefe = "../" if pfad.startswith("en/") else ""
    if lang == "de":
        nav = f'<a href="{tiefe}index.html">Start</a><a href="{tiefe}hilfe.html">Hilfe</a><a href="{tiefe}presse.html">Presse</a><a href="{tiefe}impressum.html">Impressum</a><a href="{tiefe}datenschutz.html">Datenschutz</a><a href="{tiefe}en/index.html">English</a>'
        fuss = f'<a href="{tiefe}impressum.html">Impressum</a> · <a href="{tiefe}datenschutz.html">Datenschutz</a>'
    else:
        nav = f'<a href="{tiefe}en/index.html">Home</a><a href="{tiefe}en/help.html">Help</a><a href="{tiefe}en/press.html">Press</a><a href="{tiefe}en/legal-notice.html">Legal notice</a><a href="{tiefe}en/privacy.html">Privacy</a><a href="{tiefe}index.html">Deutsch</a>'
        fuss = f'<a href="{tiefe}en/legal-notice.html">Legal notice</a> · <a href="{tiefe}en/privacy.html">Privacy</a>'
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="U1C7p6n4j1sWjfHhn3EOZlbZGuWYdE9bL_N-Xs4bCSU">
<title>{titel} · SeeeK-Automation</title>
<link rel="stylesheet" href="{tiefe}style.css">
</head>
<body>
<header><div><strong>SeeeK-Automation</strong><br><nav>{nav}</nav></div></header>
<main>
{inhalt}
</main>
<footer><div>© 2026 {FIRMA} · {fuss}</div></footer>
</body>
</html>
'''
    ziel = os.path.join(ZIEL, pfad)
    os.makedirs(os.path.dirname(ziel) or ZIEL, exist_ok=True)
    open(ziel, "w", encoding="utf-8").write(html)


def galerie(sp, tiefe, alts):
    """Reihe kleiner Spielbilder (keine Skripte)."""
    return '<div class="galerie">' + ''.join(f'<img src="{tiefe}bilder/spiel_{sp}_{i}.jpg" width="180" height="390" alt="{a}" loading="lazy">' for i, a in enumerate(alts, 1)) + '</div>'

de_alts = ['Karte von Nord- und Ostsee', 'Markt in Lübeck', 'Wismar tritt der Hanse bei', 'Angebot des Rivalen', 'Briefe im Kontor', 'Zwei Koggen auf See']
en_alts = ['Map of the North Sea and the Baltic', 'Market in Lübeck', 'Wismar joins the Hanse', 'An offer from the rival', 'Letters in the counting house', 'Two cogs at sea']

# ---------- Startseite ----------
seite("index.html", "de", "Start", f'''
<h1>Kogge &amp; Kontor</h1>
<p><img src="bilder/titelbild_de.jpg" width="1024" height="500" alt="Kogge &amp; Kontor – Handelssimulation zur Zeit der Hanse" class="breit"></p>
<p>Lübeck, im Frühjahr 1241. Der Vater ist auf See geblieben, das Handelshaus der Familie steckt tief in Schulden beim Rat.
Mit einer alten Kogge und 1.000 Mark kaufst du Waren dort, wo sie günstig sind, segelst über Ostsee und Nordsee und verkaufst sie dort, wo man sie braucht.</p>
<ul>
<li>Lebendige Märkte mit zehn Waren, jede Stadt mit eigenen Preisen</li>
<li>Die Hanse wächst mit dir: Städte treten bei, wenn du ihnen lieferst</li>
<li>Eine Geschichte in Briefen, ein Rivale und schwierige Entscheidungen</li>
<li>Stürme, Seeräuber, Winter, eine Flotte und Generationen</li>
<li>Offline, ohne Spielwährung, ohne Lootboxen; Werbung nur, wenn du einen Bonus willst</li>
</ul>
<div class="galerie"><img src="bilder/spiel_de_1.jpg" width="180" height="390" alt="Karte von Nord- und Ostsee" loading="lazy"><img src="bilder/spiel_de_2.jpg" width="180" height="390" alt="Markt in Lübeck" loading="lazy"><img src="bilder/spiel_de_3.jpg" width="180" height="390" alt="Wismar tritt der Hanse bei" loading="lazy"><img src="bilder/spiel_de_4.jpg" width="180" height="390" alt="Angebot des Rivalen" loading="lazy"><img src="bilder/spiel_de_5.jpg" width="180" height="390" alt="Briefe im Kontor" loading="lazy"><img src="bilder/spiel_de_6.jpg" width="180" height="390" alt="Zwei Koggen auf See" loading="lazy"></div>
<p>Für Android, auf Deutsch und Englisch. <small>Das Spiel befindet sich in der Entwicklung. Der Link zu Google Play folgt.</small></p>
<p>Community: Neuigkeiten, Fragen und Ideen auf unserem <a href="https://discord.gg/s8jj3GUyj5">Discord-Server</a>.<br>
Presse und Videos: <a href="presse.html">Pressemappe</a>.</p>
<h2>Über uns</h2>
<p>{FIRMA}, Wismar. Kontakt: <a href="mailto:development@data-fux.de">development@data-fux.de</a></p>
''')
seite("en/index.html", "en", "Home", f'''
<h1>Kogge &amp; Kontor</h1>
<p><img src="../bilder/titelbild_en.jpg" width="1024" height="500" alt="Kogge &amp; Kontor – a trading sim in the age of the Hanse" class="breit"></p>
<p>Lübeck, spring 1241. Your father was lost at sea, and the family trading house owes the city council a fortune.
With an old cog and 1,000 marks you buy goods where they are cheap, sail the Baltic and the North Sea, and sell where they are needed.</p>
<ul>
<li>Living markets with ten goods, every city with its own prices</li>
<li>The Hanse grows with you: cities join the league when you deliver</li>
<li>A story told in letters, a rival and hard choices</li>
<li>Storms, pirates, winter, a fleet and generations</li>
<li>Offline, no premium currency, no loot boxes; ads only when you choose a bonus</li>
</ul>
<div class="galerie"><img src="../bilder/spiel_en_1.jpg" width="180" height="390" alt="Map of the North Sea and the Baltic" loading="lazy"><img src="../bilder/spiel_en_2.jpg" width="180" height="390" alt="Market in Lübeck" loading="lazy"><img src="../bilder/spiel_en_3.jpg" width="180" height="390" alt="Wismar joins the Hanse" loading="lazy"><img src="../bilder/spiel_en_4.jpg" width="180" height="390" alt="An offer from the rival" loading="lazy"><img src="../bilder/spiel_en_5.jpg" width="180" height="390" alt="Letters in the counting house" loading="lazy"><img src="../bilder/spiel_en_6.jpg" width="180" height="390" alt="Two cogs at sea" loading="lazy"></div>
<p>For Android, in English and German. <small>The game is in development. A Google Play link will follow.</small></p>
<p>Community: news, questions and ideas on our <a href="https://discord.gg/s8jj3GUyj5">Discord server</a>.<br>
Press and creators: <a href="press.html">press kit</a>.</p>
<h2>About us</h2>
<p>{FIRMA}, Wismar, Germany. Contact: <a href="mailto:development@data-fux.de">development@data-fux.de</a></p>
''')

# ---------- Impressum ----------
IMP_DE = f'''
<h1>Impressum</h1>
<p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG). Gilt für diese Website und die App „Kogge &amp; Kontor“.</p>
<p>{FIRMA}<br>{ADR}</p>
<p><strong>Vertreten durch den Geschäftsführer:</strong> Enrico Neubauer</p>
<p><strong>Kontakt</strong><br>
E-Mail: development@data-fux.de<br>
Telefon: 0172 4930684</p>
<p><strong>Registereintrag</strong><br>
Registergericht: Amtsgericht Schwerin<br>
Registernummer: HRB 15530</p>
<p><strong>Umsatzsteuer-Identifikationsnummer</strong> gemäß § 27a Umsatzsteuergesetz: DE461134458</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
'''
seite("impressum.html", "de", "Impressum", IMP_DE)
seite("en/legal-notice.html", "en", "Legal notice", f'''
<h1>Legal notice</h1>
<p>Information pursuant to § 5 of the German Digital Services Act (DDG). Applies to this website and the app “Kogge &amp; Kontor”.</p>
<p>{FIRMA}<br>{ADR.replace("Deutschland","Germany")}</p>
<p><strong>Represented by the managing director:</strong> Enrico Neubauer</p>
<p><strong>Contact</strong><br>
Email: development@data-fux.de<br>
Phone: +49 172 4930684</p>
<p><strong>Commercial register</strong><br>
Register court: Amtsgericht Schwerin (Germany)<br>
Register number: HRB 15530</p>
<p><strong>VAT ID</strong> pursuant to § 27a of the German VAT Act: DE461134458</p>
<h2>Consumer dispute resolution</h2>
<p>We are neither willing nor obliged to take part in dispute resolution proceedings before a consumer arbitration board.</p>
<p><small>The German version is legally binding.</small></p>
''')

# ---------- Datenschutz ----------
DS_DE = f'''
<h1>Datenschutzerklärung</h1>
<p><small>Stand: {STAND}. Gilt für die Website app.seeek-automation.de und die Android-App „Kogge &amp; Kontor“.</small></p>

<h2>1. Verantwortlicher</h2>
<p>{FIRMA}<br>{ADR}<br>E-Mail: development@data-fux.de</p>

<h2>2. Die App „Kogge &amp; Kontor“</h2>
<p><strong>Die App erhebt keine personenbezogenen Daten.</strong> Sie enthält keine Werbung,
keine Analyse- oder Tracking-Werkzeuge und kein Benutzerkonto. Der Spielstand, der gewählte Familienname und die Einstellungen
(z. B. Sprache) werden auf Ihrem Gerät gespeichert und nicht an uns übertragen.</p>
<p><strong>Android-Sicherung:</strong> Ist auf Ihrem Gerät die Google-Sicherung eingeschaltet, sichert Android diese Daten automatisch und verschlüsselt
in Ihrem Google-Konto (Google Drive, zählt nicht zu Ihrem Speicherplatz) und stellt sie bei einer Neuinstallation oder auf einem neuen Gerät wieder her.
Das übernimmt Google als eigener Verantwortlicher; wir haben darauf keinen Zugriff. Sie können die Sicherung in den Android-Einstellungen abschalten.</p>
<p><strong>Kauf der Vollversion (ab Version 0.21):</strong> Für den Kauf enthält die App die Kauf-Schnittstelle von Google Play
(Google Play Billing Library) und dafür eine Internet-Berechtigung. Frühere Versionen haben keine Internet-Berechtigung.
Die App fragt beim Start bei Google Play ab, ob die Vollversion mit Ihrem Google-Konto gekauft wurde, und speichert das Ergebnis
auf Ihrem Gerät; an uns überträgt sie nichts. Die Zahlung wickelt Google in eigener Verantwortung ab, Ihre Zahlungsdaten sehen wir nicht.
Google stellt uns Angaben zur Bestellung bereit (z. B. Bestellnummer, Zeitpunkt, Preis und Land). Wir nutzen sie für Abrechnung,
Rückfragen und Erstattungen (Art. 6 Abs. 1 lit. b DSGVO) und bewahren sie auf, soweit das Steuerrecht es verlangt (Art. 6 Abs. 1 lit. c DSGVO).</p>

<h2>3. Google Play</h2>
<p>Die App wird über Google Play vertrieben. Für Download, Updates und gegebenenfalls Käufe verarbeitet Google Ireland Limited Daten
in eigener Verantwortung nach der <a href="https://policies.google.com/privacy">Datenschutzerklärung von Google</a>.
Google stellt uns zusammengefasste Statistiken (z. B. Zahl der Installationen) sowie Absturz- und Leistungsberichte zur Verfügung,
sofern Sie dem auf Ihrem Gerät zugestimmt haben. Diese Berichte enthalten technische Angaben wie Gerätemodell und Android-Version;
wir können daraus keine Person bestimmen. Wir nutzen sie, um Fehler zu beheben (Art. 6 Abs. 1 lit. f DSGVO, berechtigtes Interesse an einer fehlerfreien App).</p>

<h2>4. Diese Website</h2>
<p>Die Website setzt keine Cookies, lädt keine externen Schriften oder Skripte und verwendet keine Analyse-Werkzeuge.
Sie wird über GitHub Pages bereitgestellt (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA).
Beim Aufruf protokolliert GitHub die IP-Adresse der Besucher aus Sicherheitsgründen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO
(berechtigtes Interesse an einer sicheren und erreichbaren Website). GitHub ist nach dem EU-US Data Privacy Framework zertifiziert;
die Übermittlung in die USA stützt sich auf den Angemessenheitsbeschluss der EU-Kommission (Art. 45 DSGVO).
Näheres: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>

<h2>5. Kontakt per E-Mail</h2>
<p>Wenn Sie uns schreiben, etwa mit Rückmeldungen zum Spiel, verarbeiten wir Ihre E-Mail-Adresse und den Inhalt nur, um Ihre Anfrage zu beantworten
(Art. 6 Abs. 1 lit. b bzw. f DSGVO). Das gilt auch für den Menüpunkt „Fehler melden“ in der App: Er öffnet Ihr Mailprogramm mit einer vorbereiteten Nachricht (Spielversion, Android-Version, Gerätemodell, Spielstand-Übersicht), die Sie vor dem Absenden ansehen und ändern können; die App selbst sendet nichts. Wir löschen die Daten, wenn die Anfrage erledigt ist und keine gesetzlichen Aufbewahrungspflichten bestehen.</p>

<h2>6. Discord-Server</h2>
<p>Wir betreiben einen Discord-Server zum Spiel. Der Link auf dieser Website ist ein einfacher Link; Discord wird erst aufgerufen, wenn Sie ihn anklicken.
Wenn Sie dem Server beitreten, verarbeitet die Discord Inc. Ihre Daten nach ihrer eigenen <a href="https://discord.com/privacy">Datenschutzerklärung</a>.
Wir sehen dort Ihren Benutzernamen, Ihr Profilbild und Ihre Nachrichten im Server und nutzen sie nur für den Austausch über das Spiel,
etwa um Fehlermeldungen zu beantworten (Art. 6 Abs. 1 lit. f DSGVO, berechtigtes Interesse an Kontakt mit den Spielern). Nachrichten können Sie selbst löschen.</p>

<h2>7. Teilnahme am Test</h2>
<p>Vor der Veröffentlichung testen wir die App in einem geschlossenen Test über Google Play. Wenn Sie teilnehmen, verarbeiten wir dafür
die E-Mail-Adresse Ihres Google-Kontos: entweder, weil wir sie auf Ihren Wunsch in die Testerliste der Play Console eintragen, oder weil Sie
unserer Google-Gruppe für Tester beitreten (als Inhaber sehen wir dort die Adressen der Mitglieder). Für Rückmeldungen nutzen wir Google Formulare;
wir fragen dort keine Namen oder Kontaktdaten ab, sondern nur eine Testernummer oder ein selbst gewähltes Kürzel. Google Formulare, Google Groups
und die Play Console werden von Google bereitgestellt (Google Ireland Limited bzw. Google LLC, USA; Google LLC ist nach dem EU-US Data Privacy Framework
zertifiziert, Art. 45 DSGVO). Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO (Teilnahme am Test auf Ihren Wunsch). Sie können jederzeit austreten:
Gruppe verlassen bzw. uns per E-Mail um Entfernung bitten. Testerlisten und die Gruppe löschen wir spätestens drei Monate nach Ende des Tests;
die Antworten aus den Formularen werten wir ohne Personenbezug aus.</p>

<h2>8. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18),
Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21).
Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), etwa bei der Behörde Ihres Wohnorts
oder der für unseren Sitz zuständigen Behörde.</p>

<h2>9. Änderungen</h2>
<p>Sollte die App künftig Werbung enthalten, passen wir diese Erklärung vor dem entsprechenden Update an.</p>
'''
seite("datenschutz.html", "de", "Datenschutz", DS_DE)

DS_EN = f'''
<h1>Privacy policy</h1>
<p><small>Last updated: 30 December 2026. Applies to the website app.seeek-automation.de and the Android app “Kogge &amp; Kontor”.</small></p>

<h2>1. Controller</h2>
<p>{FIRMA}<br>{ADR.replace("Deutschland","Germany")}<br>Email: development@data-fux.de</p>

<h2>2. The app “Kogge &amp; Kontor”</h2>
<p><strong>The app does not collect any personal data.</strong> It contains no ads,
no analytics or tracking tools and no user account. Your saved game, the family name you choose and your settings
(e.g. language) are stored on your device and are not transmitted to us.</p>
<p><strong>Android backup:</strong> If Google backup is turned on for your device, Android automatically backs up this data, encrypted,
to your Google account (Google Drive, not counted against your storage) and restores it when you reinstall the app or set up a new device.
Google does this as an independent controller; we have no access to it. You can turn backup off in your Android settings.</p>
<p><strong>Buying the full version (from version 0.21):</strong> For the purchase, the app includes the Google Play purchase interface
(Google Play Billing Library) and therefore has an internet permission. Earlier versions have no internet permission.
When it starts, the app asks Google Play whether the full version was bought with your Google account and stores the result
on your device; it sends nothing to us. Google processes the payment as an independent controller, and we do not see your payment details.
Google provides us with order information (e.g. order number, time, price and country). We use it for accounting,
enquiries and refunds (Art. 6(1)(b) GDPR) and keep it for as long as tax law requires (Art. 6(1)(c) GDPR).</p>

<h2>3. Google Play</h2>
<p>The app is distributed through Google Play. For downloads, updates and any purchases, Google Ireland Limited processes data
as an independent controller under <a href="https://policies.google.com/privacy">Google's privacy policy</a>.
Google provides us with aggregated statistics (e.g. number of installs) and crash and performance reports,
if you have agreed to this on your device. These reports contain technical details such as device model and Android version;
they do not allow us to identify you. We use them to fix bugs (Art. 6(1)(f) GDPR, legitimate interest in an app that works correctly).</p>

<h2>4. This website</h2>
<p>This website sets no cookies, loads no external fonts or scripts and uses no analytics tools.
It is hosted on GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA).
GitHub logs visitors' IP addresses for security purposes. The legal basis is Art. 6(1)(f) GDPR
(legitimate interest in a secure and available website). GitHub is certified under the EU-U.S. Data Privacy Framework;
transfers to the USA are based on the European Commission's adequacy decision (Art. 45 GDPR).
See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>

<h2>5. Contact by email</h2>
<p>If you write to us, for example with feedback on the game, we process your email address and the content only to answer your request
(Art. 6(1)(b) or (f) GDPR). This also applies to the “Report a bug” menu item in the app: it opens your email app with a prepared message (game version, Android version, device model, game progress summary) that you can review and edit before sending; the app itself sends nothing. We delete the data once the request is settled, unless statutory retention periods apply.</p>

<h2>6. Discord server</h2>
<p>We run a Discord server for the game. The link on this website is a plain link; Discord is only contacted when you click it.
If you join the server, Discord Inc. processes your data under its own <a href="https://discord.com/privacy">privacy policy</a>.
There we see your username, profile picture and your messages on the server, and use them only to talk about the game,
for example to answer bug reports (Art. 6(1)(f) GDPR, legitimate interest in contact with players). You can delete your messages yourself.</p>

<h2>7. Taking part in the test</h2>
<p>Before release we test the app in a closed test on Google Play. If you take part, we process the email address of your Google account for this:
either because we add it to the tester list in the Play Console at your request, or because you join our Google Group for testers
(as the group owner we can see members' addresses). For feedback we use Google Forms; we do not ask for names or contact details there,
only for a tester number or a nickname you choose. Google Forms, Google Groups and the Play Console are provided by Google
(Google Ireland Limited or Google LLC, USA; Google LLC is certified under the EU-U.S. Data Privacy Framework, Art. 45 GDPR).
The legal basis is Art. 6(1)(b) GDPR (taking part in the test at your request). You can leave at any time: leave the group or ask us by email to remove you.
We delete tester lists and the group no later than three months after the test ends; we evaluate form answers without reference to individuals.</p>

<h2>8. Your rights</h2>
<p>You have the right of access (Art. 15 GDPR), rectification (Art. 16), erasure (Art. 17), restriction of processing (Art. 18),
data portability (Art. 20) and to object to processing based on legitimate interests (Art. 21).
You may also lodge a complaint with a data protection supervisory authority (Art. 77 GDPR), for example in your place of residence
or the authority responsible for our registered office.</p>

<h2>9. Changes</h2>
<p>If the app includes ads in the future, we will update this policy before releasing that update.</p>
<p><small>The German version is legally binding.</small></p>
'''
seite("en/privacy.html", "en", "Privacy policy", DS_EN)

# ---------- Hilfe (FAQ) ----------
def fragen(liste):
    """Fragen und Antworten als aufklappbare Abschnitte (reines HTML, keine Skripte)."""
    return '\n'.join(f'<details><summary>{f}</summary>\n<p>{a}</p>\n</details>' for f, a in liste)

HILFE_DE = [
    ("Was kostet das Spiel?",
     "Die erste Epoche ist kostenlos spielbar. Die Vollversion ist ein einmaliger Kauf über Google Play und schaltet die weiteren Epochen frei. "
     "Es gibt keine Spielwährung, keine Lootboxen und kein Abo. Den Preis zeigt Google Play an."),
    ("Gibt es Werbung?",
     "Nur wenn du sie willst: An einigen Stellen kannst du dir freiwillig ein kurzes Video ansehen und bekommst dafür einen Bonus. "
     "Ein Video läuft nur, wenn du auf den Knopf tippst, nie mitten im Spiel."),
    ("Brauche ich eine Internetverbindung?",
     "Nein. Das Spiel läuft komplett offline. Nur die Bonus-Videos und der Kauf der Vollversion brauchen eine Verbindung; ohne Internet sind diese Knöpfe ausgegraut."),
    ("Wie wird mein Spiel gespeichert?",
     "Automatisch nach jeder Aktion und wenn du die App verlässt. Du musst nichts tun."),
    ("Was passiert mit meinem Spielstand bei einem neuen Handy oder nach dem Deinstallieren?",
     "Android sichert deinen Spielstand automatisch in deinem Google-Konto, wenn die Gerätesicherung eingeschaltet ist "
     "(Einstellungen → Google → Sicherung). Auf einem neuen Handy oder nach dem Neuinstallieren wird er dann zurückgespielt. "
     "Die Sicherung läuft etwa einmal am Tag, meist nachts im WLAN; die letzten Stunden können also fehlen. Ohne Gerätesicherung ist der Spielstand nach dem Deinstallieren weg."),
    ("Ich habe die Vollversion gekauft. Wie bekomme ich sie auf einem neuen Gerät?",
     "Der Kauf ist an dein Google-Konto gebunden. Melde dich bei Google Play mit demselben Konto an und installiere das Spiel; die Vollversion wird dann wieder freigeschaltet. "
     "Wenn das nicht klappt, schreib uns mit dem Datum des Kaufs (ohne Zahlungsdaten)."),
    ("Wie stelle ich die Sprache um?",
     "Im Menü (oben rechts) auf „English“ tippen. Im englischen Spiel heißt der Punkt „Deutsch“."),
    ("Die Schrift ist mir zu klein.",
     "Im Menü „Große Schrift“ einschalten. Das Spiel wird dann mit größeren Texten und Knöpfen neu aufgebaut."),
    ("Ich weiß nicht weiter. Wo gibt es Hilfe im Spiel?",
     "Im Menü findest du „Erste Fahrt mit Johann“ (die geführte erste Reise), „Johanns Tipps“ und „Hinweise anzeigen“. "
     "Fragen kannst du auch auf unserem <a href=\"https://discord.gg/s8jj3GUyj5\">Discord-Server</a> stellen."),
    ("Wie schalte ich Geräusche oder Musik aus?",
     "Im Menü „Geräusche“ oder „Musik“ antippen. Der Haken zeigt, was an ist."),
    ("Wie fange ich ein neues Spiel an?",
     "Im Menü „Neues Spiel“ wählen. Achtung: Dein aktuelles Spiel wird dabei gelöscht; das Spiel fragt vorher nach."),
    ("Ich habe einen Fehler gefunden.",
     "Im Menü „Fehler melden“ antippen. Es öffnet sich deine E-Mail-App mit Spielversion, Android-Version und Gerät schon eingetragen; "
     "beschreib kurz, was passiert ist. Oder schreib direkt an <a href=\"mailto:development@data-fux.de\">development@data-fux.de</a>."),
    ("Wie bekomme ich mein Geld zurück?",
     "Erstattungen laufen über Google Play. Google erklärt das auf der Seite "
     "<a href=\"https://support.google.com/googleplay/answer/2479637?hl=de\">Erstattungen bei Google Play</a>. "
     "Du kannst uns auch direkt schreiben, wir helfen gern."),
    ("Welche Daten sammelt das Spiel?",
     "Das steht in unserer <a href=\"datenschutz.html\">Datenschutzerklärung</a>."),
]
HILFE_EN = [
    ("How much does the game cost?",
     "The first era is free to play. The full version is a one-time purchase on Google Play and unlocks the later eras. "
     "There is no premium currency, no loot boxes and no subscription. Google Play shows the price."),
    ("Are there ads?",
     "Only if you want them: in a few places you can choose to watch a short video for a bonus. "
     "A video only plays when you tap the button, never in the middle of the game."),
    ("Do I need an internet connection?",
     "No. The game plays fully offline. Only the bonus videos and buying the full version need a connection; without internet those buttons are greyed out."),
    ("How is my game saved?",
     "Automatically after every action and when you leave the app. You don't have to do anything."),
    ("What happens to my save on a new phone or after uninstalling?",
     "Android backs up your save to your Google account automatically if device backup is turned on "
     "(Settings → Google → Backup). On a new phone or after reinstalling, it is restored. "
     "Backups run about once a day, usually at night on Wi-Fi, so the last few hours may be missing. Without device backup, the save is gone after uninstalling."),
    ("I bought the full version. How do I get it on a new device?",
     "The purchase is tied to your Google account. Sign in to Google Play with the same account and install the game; the full version is unlocked again. "
     "If that doesn't work, email us with the date of purchase (no payment details)."),
    ("How do I change the language?",
     "Open the menu (top right) and tap “Deutsch”. In the German game the item is called “English”."),
    ("The text is too small.",
     "Turn on “Large text” in the menu. The game rebuilds its screens with bigger text and buttons."),
    ("I'm stuck. Where can I get help in the game?",
     "The menu has “First voyage with Johann” (the guided first trip), “Johann's tips” and “Show hints”. "
     "You can also ask on our <a href=\"https://discord.gg/s8jj3GUyj5\">Discord server</a>."),
    ("How do I turn off sound or music?",
     "Tap “Sound effects” or “Music” in the menu. The tick shows what is on."),
    ("How do I start a new game?",
     "Choose “New game” in the menu. Note: this deletes your current game; the game asks first."),
    ("I found a bug.",
     "Tap “Report a bug” in the menu. Your email app opens with the game version, Android version and device already filled in; "
     "just describe briefly what happened. Or email <a href=\"mailto:development@data-fux.de\">development@data-fux.de</a> directly."),
    ("How do I get a refund?",
     "Refunds are handled by Google Play. Google explains how on its page "
     "<a href=\"https://support.google.com/googleplay/answer/2479637?hl=en\">Google Play refunds</a>. "
     "You can also email us, we are happy to help."),
    ("What data does the game collect?",
     "See our <a href=\"privacy.html\">privacy policy</a>."),
]

seite("hilfe.html", "de", "Hilfe", f'''
<h1>Hilfe zu Kogge &amp; Kontor</h1>
<p>Antworten auf häufige Fragen. Deine Frage ist nicht dabei? Schreib an <a href="mailto:development@data-fux.de">development@data-fux.de</a>
oder frag auf unserem <a href="https://discord.gg/s8jj3GUyj5">Discord-Server</a>. Wir antworten in der Regel innerhalb von zwei Werktagen.</p>
<div class="fragen">
{fragen(HILFE_DE)}
</div>
''')
seite("en/help.html", "en", "Help", f'''
<h1>Help for Kogge &amp; Kontor</h1>
<p>Answers to common questions. Can't find yours? Email <a href="mailto:development@data-fux.de">development@data-fux.de</a>
or ask on our <a href="https://discord.gg/s8jj3GUyj5">Discord server</a>. We usually reply within two working days.</p>
<div class="fragen">
{fragen(HILFE_EN)}
</div>
''')

# ---------- Presse ----------
seite("presse.html", "de", "Presse", f'''
<h1>Pressemappe: Kogge &amp; Kontor</h1>
<table class="fakten">
<tr><th>Spiel</th><td>Kogge &amp; Kontor</td></tr>
<tr><th>Art</th><td>Rundenbasierte Handelssimulation zur Zeit der Hanse</td></tr>
<tr><th>Plattform</th><td>Android (Google Play)</td></tr>
<tr><th>Sprachen</th><td>Deutsch, Englisch</td></tr>
<tr><th>Preis</th><td>Kostenlos spielbar (Epoche 1); Vollversion als einmaliger Kauf</td></tr>
<tr><th>Erscheinen</th><td>in Entwicklung, geschlossener Test Anfang 2027</td></tr>
<tr><th>Entwickler</th><td>{FIRMA}, Wismar</td></tr>
</table>
<h2>Kurz</h2>
<p>Kogge &amp; Kontor ist eine Handelssimulation für das Handy: Waren günstig kaufen, mit der Kogge über Nord- und Ostsee bringen,
teurer verkaufen und ein verschuldetes Lübecker Handelshaus über Generationen groß machen. Das Spiel läuft offline,
kommt ohne Spielwährung und Lootboxen aus und erzählt seine Geschichte in Briefen.</p>
<h2>Bilder</h2>
<p><img src="bilder/symbol_512.png" width="128" height="128" alt="App-Symbol"> </p>
<div class="galerie"><img src="bilder/spiel_de_1.jpg" width="180" height="390" alt="Karte von Nord- und Ostsee" loading="lazy"><img src="bilder/spiel_de_2.jpg" width="180" height="390" alt="Markt in Lübeck" loading="lazy"><img src="bilder/spiel_de_3.jpg" width="180" height="390" alt="Wismar tritt der Hanse bei" loading="lazy"><img src="bilder/spiel_de_4.jpg" width="180" height="390" alt="Angebot des Rivalen" loading="lazy"><img src="bilder/spiel_de_5.jpg" width="180" height="390" alt="Briefe im Kontor" loading="lazy"><img src="bilder/spiel_de_6.jpg" width="180" height="390" alt="Zwei Koggen auf See" loading="lazy"></div>
<p><a href="bilder/kogge-und-kontor-presse.zip">Alle Bilder herunterladen (ZIP, ca. 6,5 MB)</a>: App-Symbol, Titelbild und Screenshots in Deutsch und Englisch.
Die Bilder dürfen für Berichte über das Spiel frei verwendet werden.</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:development@data-fux.de">development@data-fux.de</a> · <a href="https://discord.gg/s8jj3GUyj5">Discord</a><br>
Codes für die Vollversion zum Testen auf Anfrage, sobald das Spiel bei Google Play erscheint.</p>
''')
seite("en/press.html", "en", "Press", f'''
<h1>Press kit: Kogge &amp; Kontor</h1>
<table class="fakten">
<tr><th>Game</th><td>Kogge &amp; Kontor</td></tr>
<tr><th>Genre</th><td>Turn-based trading simulation set in the age of the Hanseatic League</td></tr>
<tr><th>Platform</th><td>Android (Google Play)</td></tr>
<tr><th>Languages</th><td>English, German</td></tr>
<tr><th>Price</th><td>Free to play (Era 1); full version as a one-time purchase</td></tr>
<tr><th>Release</th><td>in development, closed test in early 2027</td></tr>
<tr><th>Developer</th><td>{FIRMA}, Wismar, Germany</td></tr>
</table>
<h2>In short</h2>
<p>Kogge &amp; Kontor is a trading sim for phones: buy goods cheaply, ship them across the North Sea and the Baltic in your cog,
sell at a profit and restore an indebted Lübeck trading house over generations. It plays offline, has no premium currency
or loot boxes, and tells its story in letters.</p>
<h2>Images</h2>
<p><img src="../bilder/symbol_512.png" width="128" height="128" alt="App icon"> </p>
<div class="galerie"><img src="../bilder/spiel_en_1.jpg" width="180" height="390" alt="Map of the North Sea and the Baltic" loading="lazy"><img src="../bilder/spiel_en_2.jpg" width="180" height="390" alt="Market in Lübeck" loading="lazy"><img src="../bilder/spiel_en_3.jpg" width="180" height="390" alt="Wismar joins the Hanse" loading="lazy"><img src="../bilder/spiel_en_4.jpg" width="180" height="390" alt="An offer from the rival" loading="lazy"><img src="../bilder/spiel_en_5.jpg" width="180" height="390" alt="Letters in the counting house" loading="lazy"><img src="../bilder/spiel_en_6.jpg" width="180" height="390" alt="Two cogs at sea" loading="lazy"></div>
<p><a href="../bilder/kogge-und-kontor-presse.zip">Download all images (ZIP, about 6.5 MB)</a>: app icon, feature graphic and screenshots in English and German.
You may use them freely for coverage of the game.</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:development@data-fux.de">development@data-fux.de</a> · <a href="https://discord.gg/s8jj3GUyj5">Discord</a><br>
Full-version codes for review on request once the game is on Google Play.</p>
''')
print("fertig")
