# Erzeugt die statischen Seiten für app.seeek-automation.de (DE/EN) mit gemeinsamem Kopf und Fuß.
import os, sys
ZIEL = sys.argv[1] if len(sys.argv) > 1 else "."
P = lambda t: f'<span class="platzhalter">[{t}]</span>'

FIRMA = "SeeeK-Automation UG (haftungsbeschränkt)"
ADR = "Poeler Str. 41<br>23970 Wismar<br>Deutschland"
STAND = "16. Dezember 2026"

def seite(pfad, lang, titel, inhalt):
    """Schreibt eine HTML-Seite mit Kopf, Navigation und Fuß in der jeweiligen Sprache."""
    tiefe = "../" if pfad.startswith("en/") else ""
    if lang == "de":
        nav = f'<a href="{tiefe}index.html">Start</a><a href="{tiefe}impressum.html">Impressum</a><a href="{tiefe}datenschutz.html">Datenschutz</a><a href="{tiefe}en/index.html">English</a>'
        fuss = f'<a href="{tiefe}impressum.html">Impressum</a> · <a href="{tiefe}datenschutz.html">Datenschutz</a>'
    else:
        nav = f'<a href="{tiefe}en/index.html">Home</a><a href="{tiefe}en/legal-notice.html">Legal notice</a><a href="{tiefe}en/privacy.html">Privacy</a><a href="{tiefe}index.html">Deutsch</a>'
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

# ---------- Startseite ----------
seite("index.html", "de", "Start", f'''
<h1>SeeeK-Automation</h1>
<p>{FIRMA}</p>
<h2>Kogge &amp; Kontor</h2>
<p>Eine rundenbasierte Handelssimulation zur Zeit der Hanse für Android: Waren günstig kaufen,
mit der Kogge über Nord- und Ostsee bringen, teurer verkaufen und das Familienhaus in Lübeck wieder groß machen.</p>
<p><small>Das Spiel befindet sich in der Entwicklung. Der Link zu Google Play folgt.</small></p>
<p>Community: Neuigkeiten, Fragen und Ideen auf unserem <a href="https://discord.gg/s8jj3GUyj5">Discord-Server</a>.</p>
<p>Kontakt: <a href="mailto:development@data-fux.de">development@data-fux.de</a></p>
''')
seite("en/index.html", "en", "Home", f'''
<h1>SeeeK-Automation</h1>
<p>{FIRMA}</p>
<h2>Kogge &amp; Kontor</h2>
<p>A turn-based trading game set in the age of the Hanseatic League, for Android: buy goods cheaply,
ship them across the North Sea and the Baltic in your cog, sell at a profit and restore your family's house in Lübeck.</p>
<p><small>The game is in development. A Google Play link will follow.</small></p>
<p>Community: news, questions and ideas on our <a href="https://discord.gg/s8jj3GUyj5">Discord server</a>.</p>
<p>Contact: <a href="mailto:development@data-fux.de">development@data-fux.de</a></p>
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
<p><strong>Die App erhebt keine personenbezogenen Daten.</strong> Sie hat keine Internet-Berechtigung, enthält keine Werbung,
keine Analyse- oder Tracking-Werkzeuge und kein Benutzerkonto. Der Spielstand, der gewählte Familienname und die Einstellungen
(z. B. Sprache) werden nur auf Ihrem Gerät gespeichert und nicht an uns oder Dritte übertragen. Beim Deinstallieren der App werden sie gelöscht.</p>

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

<h2>7. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18),
Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21).
Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), etwa bei der Behörde Ihres Wohnorts
oder der für unseren Sitz zuständigen Behörde.</p>

<h2>8. Änderungen</h2>
<p>Sollte die App künftig Werbung oder Käufe innerhalb der App enthalten, passen wir diese Erklärung vor dem entsprechenden Update an.</p>
'''
seite("datenschutz.html", "de", "Datenschutz", DS_DE)

DS_EN = f'''
<h1>Privacy policy</h1>
<p><small>Last updated: 16 December 2026. Applies to the website app.seeek-automation.de and the Android app “Kogge &amp; Kontor”.</small></p>

<h2>1. Controller</h2>
<p>{FIRMA}<br>{ADR.replace("Deutschland","Germany")}<br>Email: development@data-fux.de</p>

<h2>2. The app “Kogge &amp; Kontor”</h2>
<p><strong>The app does not collect any personal data.</strong> It has no internet permission, contains no ads,
no analytics or tracking tools and no user account. Your saved game, the family name you choose and your settings
(e.g. language) are stored only on your device and are not transmitted to us or to third parties. They are deleted when you uninstall the app.</p>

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

<h2>7. Your rights</h2>
<p>You have the right of access (Art. 15 GDPR), rectification (Art. 16), erasure (Art. 17), restriction of processing (Art. 18),
data portability (Art. 20) and to object to processing based on legitimate interests (Art. 21).
You may also lodge a complaint with a data protection supervisory authority (Art. 77 GDPR), for example in your place of residence
or the authority responsible for our registered office.</p>

<h2>8. Changes</h2>
<p>If the app includes ads or in-app purchases in the future, we will update this policy before releasing that update.</p>
<p><small>The German version is legally binding.</small></p>
'''
seite("en/privacy.html", "en", "Privacy policy", DS_EN)
print("fertig")
