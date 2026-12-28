#!/usr/bin/env python3
"""Buduje angielską (en/) i niemiecką (de/) wersję strony z polskich plików.

Polska wersja jest źródłem. Po każdej zmianie tekstów w index.html lub
polityka-prywatnosci.html uruchom:  python3 narzedzia/jezyki.py
Skrypt zatrzyma się i wypisze zdania, których brakuje w słowniku poniżej.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

PAGES = {  # polski plik -> nazwa pliku w każdym języku
    'index.html': {'pl': 'index.html', 'en': 'index.html', 'de': 'index.html'},
    'polityka-prywatnosci.html': {'pl': 'polityka-prywatnosci.html', 'en': 'privacy.html', 'de': 'datenschutz.html'},
}
DIRS = {'pl': '', 'en': 'en/', 'de': 'de/'}
LOCALE = {'en': 'en_GB', 'de': 'de_DE'}
SWITCH_LABEL = {'pl': 'Język strony', 'en': 'Language', 'de': 'Sprache'}

# Polski tekst -> (angielski, niemiecki). Dłuższe wpisy podmieniane są najpierw.
T = {
 # <head>
 'Magik przez Z | Sprawdź, co warto ubezpieczyć': ('Magik przez Z | Find out what is worth insuring', 'Magik przez Z | Was sich zu versichern lohnt'),
 'Ubezpieczenia z Marcelem Mazikiem. Sprawdź, co warto ubezpieczyć, pobierz bezpłatną Mapę potrzeb w PDF i porozmawiaj o swojej ochronie.':
   ('Insurance with Marcel Mazik. Find out what is worth insuring, download a free Needs Map as a PDF and talk about your cover.',
    'Versicherungen mit Marcel Mazik. Prüfen Sie, was sich zu versichern lohnt, laden Sie Ihre kostenlose Bedarfskarte als PDF herunter und sprechen Sie mit mir über Ihren Schutz.'),
 'Odpowiedz na kilka pytań i pobierz bezpłatną Mapę potrzeb w PDF. Bez rejestracji i podawania danych.':
   ('Answer a few questions and download a free Needs Map as a PDF. No sign-up, no personal data.',
    'Beantworten Sie ein paar Fragen und laden Sie Ihre kostenlose Bedarfskarte als PDF herunter. Ohne Anmeldung, ohne persönliche Daten.'),
 'Polityka prywatności | Magik przez Z': ('Privacy policy | Magik przez Z', 'Datenschutzerklärung | Magik przez Z'),
 'Jak strona Magik przez Z traktuje Twoje dane: bez formularzy, bez śledzenia, kalkulator działa na Twoim urządzeniu.':
   ('How the Magik przez Z website treats your data: no forms, no tracking, and the questionnaire runs on your device.',
    'Wie die Website Magik przez Z mit Ihren Daten umgeht: keine Formulare, kein Tracking, der Fragebogen läuft auf Ihrem Gerät.'),
 # nagłówek i menu
 'Przejdź do treści': ('Skip to content', 'Zum Inhalt springen'),
 'aria-label="Nawigacja główna"': ('aria-label="Main navigation"', 'aria-label="Hauptnavigation"'),
 'aria-label="Nawigacja mobilna"': ('aria-label="Mobile navigation"', 'aria-label="Mobile Navigation"'),
 'aria-label="Włącz tryb jasny"': ('aria-label="Switch to mode: light"', 'aria-label="Modus wechseln: hell"'),
 '<span aria-hidden="true">Jasny</span>': ('<span aria-hidden="true">Light</span>', '<span aria-hidden="true">Hell</span>'),
 '>Obszary ochrony<': ('>Areas of cover<', '>Schutzbereiche<'),
 '>Mapa potrzeb<': ('>Needs Map<', '>Bedarfskarte<'),
 '>O mnie<': ('>About me<', '>Über mich<'),
 '>Pytania<': ('>FAQ<', '>Fragen<'),
 '>Kontakt<': ('>Contact<', '>Kontakt<'),
 '<h1>Polityka prywatności</h1>': ('<h1>Privacy policy</h1>', '<h1>Datenschutzerklärung</h1>'),
 '>Polityka prywatności<': ('>Privacy policy<', '>Datenschutz<'),
 # hero
 'Sprawdź, co warto <span class="chrome">ubezpieczyć.</span>': ('Find out what is <span class="chrome">worth insuring.</span>', 'Was lohnt sich <span class="chrome">zu versichern?</span>'),
 'Odpowiedz na kilka pytań i pobierz listę tematów, które warto omówić przed wyborem polisy.':
   ('Answer a few questions and download a list of topics worth discussing before you choose a policy.',
    'Beantworten Sie ein paar Fragen und laden Sie eine Liste der Themen herunter, die Sie vor der Wahl einer Police besprechen sollten.'),
 '>Otwórz Mapę potrzeb<': ('>Open the Needs Map<', '>Bedarfskarte öffnen<'),
 '>Porozmawiajmy<': ('>Let’s talk<', '>Sprechen wir<'),
 'alt="Marcel jako uśmiechnięta postać wychodzi z tabletu i podaje kartkę „Twoja polisa”"':
   ('alt="Marcel as a smiling character stepping out of a tablet with a card that says “Your policy”"',
    'alt="Marcel als lächelnde Figur steigt aus einem Tablet und hält eine Karte mit der Aufschrift „Ihre Police“"'),
 'assets/img/awatar-hero.webp': ('assets/img/awatar-hero-en.webp', 'assets/img/awatar-hero-de.webp'),
 # liczniki
 'aria-label="Mapa potrzeb w liczbach"': ('aria-label="The Needs Map in numbers"', 'aria-label="Die Bedarfskarte in Zahlen"'),
 'tematy, w których mogę Ci pomóc.': ('topics I can help you with.', 'Themen, bei denen ich Ihnen helfen kann.'),
 'obszarów ochrony: od życia i zdrowia po firmę, transport i gospodarstwo.': ('areas of cover, from life and health to business, transport and farming.', 'Schutzbereiche, von Leben und Gesundheit bis zu Unternehmen, Transport und Landwirtschaft.'),
 'obszarów ochrony: życie, dom, auto, podróże, firma i OC zawodowe.': ('areas of cover: life, home, car, travel, business and professional liability.', 'Schutzbereiche: Leben, Zuhause, Auto, Reisen, Unternehmen und Berufshaftpflicht.'),
 'odpowiedzi zostaje tylko dla Ciebie.': ('of your answers stay with you.', 'Ihrer Antworten bleiben bei Ihnen.'),
 # obszary
 'Co chcesz <span class="chrome">zabezpieczyć?</span>': ('What do you want <span class="chrome">to protect?</span>', 'Was möchten Sie <span class="chrome">absichern?</span>'),
 '<h3>Życie i zdrowie</h3>': ('<h3>Life and health</h3>', '<h3>Leben und Gesundheit</h3>'),
 'alt="Marcel trzyma czarny parasol nad uśmiechniętą rodziną"': ('alt="Marcel holding a black umbrella over a smiling family"', 'alt="Marcel hält einen schwarzen Schirm über eine lächelnde Familie"'),
 'Jak poradzisz sobie z ratami i wydatkami, jeśli zabraknie dochodu? Co chcesz zabezpieczyć dla bliskich?':
   ('How would you cover loan repayments and bills if your income stopped? What do you want to secure for your loved ones?',
    'Wie würden Sie Kreditraten und Ausgaben stemmen, wenn Ihr Einkommen wegfällt? Was möchten Sie für Ihre Liebsten absichern?'),
 '>Pytania o życie i zdrowie<': ('>Questions about life and health<', '>Fragen zu Leben und Gesundheit<'),
 '<h3>Dom i mieszkanie</h3>': ('<h3>Home and flat</h3>', '<h3>Haus und Wohnung</h3>'),
 'alt="Marcel wychodzi z domu z otwartymi ramionami"': ('alt="Marcel walking out of his house with open arms"', 'alt="Marcel kommt mit offenen Armen aus seinem Haus"'),
 'Sprawdź, co chcesz objąć ochroną: mury, wyposażenie lub szkody wyrządzone sąsiadom.':
   ('Decide what you want covered: the building, its contents or damage you cause to your neighbours.',
    'Legen Sie fest, was geschützt sein soll: das Gebäude, der Hausrat oder Schäden, die Sie Nachbarn zufügen.'),
 '>Pytania o dom<': ('>Questions about your home<', '>Fragen zum Zuhause<'),
 '<h3>Samochód i podróże</h3>': ('<h3>Car and travel</h3>', '<h3>Auto und Reisen</h3>'),
 'alt="Marcel z kluczykami opiera się o granatowe auto"': ('alt="Marcel with car keys, leaning on a car"', 'alt="Marcel mit Autoschlüssel, an ein Auto gelehnt"'),
 'alt="Marcel z kluczykami opiera się o czerwone auto"': ('alt="Marcel with car keys, leaning on a red car"', 'alt="Marcel mit Autoschlüssel, an ein rotes Auto gelehnt"'),
 'Oddziel obowiązkowe OC od pomocy po awarii i kosztów leczenia podczas podróży.':
   ('Tell compulsory motor liability (OC) apart from breakdown assistance and medical costs while travelling.',
    'Unterscheiden Sie die Pflicht-Kfz-Haftpflicht (OC) von Pannenhilfe und Behandlungskosten auf Reisen.'),
 '>Pytania o auto i wyjazdy<': ('>Questions about cars and trips<', '>Fragen zu Auto und Reisen<'),
 '<h3>Firma i zarząd</h3>': ('<h3>Business and management</h3>', '<h3>Unternehmen und Geschäftsführung</h3>'),
 'alt="Marcel ściska dłoń właściciela firmy"': ('alt="Marcel shaking hands with a business owner"', 'alt="Marcel schüttelt einem Unternehmer die Hand"'),
 'Zobacz, czym różni się OC firmy od odpowiedzialności jej zarządu (D&amp;O).':
   ('See how business liability insurance differs from directors’ and officers’ liability (D&amp;O).',
    'Sehen Sie, wie sich die Betriebshaftpflicht von der Managerhaftung (D&amp;O) unterscheidet.'),
 '>Pytania o firmę<': ('>Questions about your business<', '>Fragen zum Unternehmen<'),
 '<h3>Samochód</h3>': ('<h3>Car</h3>', '<h3>Auto</h3>'),
 'Oddziel obowiązkowe OC od autocasco, pomocy po awarii i ochrony kierowcy.': ('Tell compulsory motor liability (OC) apart from comprehensive cover (AC), breakdown assistance and driver protection.', 'Unterscheiden Sie die Pflicht-Kfz-Haftpflicht (OC) von Vollkasko (AC), Pannenhilfe und Fahrerschutz.'),
 '>Pytania o auto<': ('>Questions about your car<', '>Fragen zum Auto<'),
 '<h3>Podróże</h3>': ('<h3>Travel</h3>', '<h3>Reisen</h3>'),
 'alt="Marcel z walizką i paszportem gotowy do podróży"': ('alt="Marcel with a suitcase and passport, ready to travel"', 'alt="Marcel mit Koffer und Reisepass, bereit für die Reise"'),
 'Koszty leczenia za granicą, bagaż, odwołany lot. Sprawdź, czego potrzebujesz na wyjazd.': ('Medical costs abroad, luggage, a cancelled flight. Find out what you need for your trip.', 'Behandlungskosten im Ausland, Gepäck, ein gestrichener Flug. Prüfen Sie, was Sie für die Reise brauchen.'),
 '>Pytania o podróże<': ('>Questions about travel<', '>Fragen zu Reisen<'),
 '<h3>OC zawodowe</h3>': ('<h3>Professional liability</h3>', '<h3>Berufshaftpflicht</h3>'),
 'alt="Marcel podaje polisę lekarce, obok stoi inżynier"': ('alt="Marcel hands a policy to a doctor, with an engineer beside them"', 'alt="Marcel überreicht einer Ärztin eine Police, daneben ein Ingenieur"'),
 'Lekarz, księgowa, architekt, prawnik: błąd w pracy może kosztować. Zobacz, jak się przed tym chronić.': ('Doctor, accountant, architect, lawyer: a mistake at work can be costly. See how to protect yourself.', 'Ärztin, Steuerberater, Architektin, Anwalt: Ein Fehler im Beruf kann teuer werden. Sehen Sie, wie Sie sich schützen.'),
 '>Pytania o OC zawodowe<': ('>Questions about professional liability<', '>Fragen zur Berufshaftpflicht<'),
 'Wybierz swoje obszary, odpowiedz na pytania i pobierz bezpłatną Mapę potrzeb w PDF. Bez rejestracji i podawania danych.': ('Choose your areas, answer the questions and download a free Needs Map as a PDF. No sign-up, no personal data.', 'Wählen Sie Ihre Bereiche, beantworten Sie die Fragen und laden Sie Ihre kostenlose Bedarfskarte als PDF herunter. Ohne Anmeldung, ohne persönliche Daten.'),
 'Wybierz swoje obszary, odpowiedz na pytania i pobierz listę tematów, które warto omówić przed wyborem polisy.': ('Choose your areas, answer the questions and download a list of topics worth discussing before you choose a policy.', 'Wählen Sie Ihre Bereiche, beantworten Sie die Fragen und laden Sie eine Liste der Themen herunter, die Sie vor der Wahl einer Police besprechen sollten.'),
 # manifest
 'Najpierw zrozum, co obejmuje polisa. Dopiero potem ją podpisz.': ('First understand what the policy covers. Only then sign it.', 'Verstehen Sie zuerst, was die Police abdeckt. Erst dann unterschreiben Sie.'),
 # jak to działa
 '>Jak to działa<': ('>How it works<', '>So funktioniert es<'),
 'Odpowiedz na kilka prostych pytań <span class="chrome">i dowiedz się, czego potrzebujesz.</span>': ('Answer a few simple questions <span class="chrome">and find out what you need.</span>', 'Beantworten Sie ein paar einfache Fragen <span class="chrome">und erfahren Sie, was Sie brauchen.</span>'),
 '<strong>Zaznacz, co Cię dotyczy</strong><p>Możesz pominąć każde pytanie.</p>': ('<strong>Tick what applies to you</strong><p>You can skip any question.</p>', '<strong>Kreuzen Sie an, was zutrifft</strong><p>Jede Frage können Sie überspringen.</p>'),
 '<strong>Sprawdź podsumowanie</strong><p>Zobacz tematy do rozmowy i dokumenty, które warto przygotować.</p>': ('<strong>Check the summary</strong><p>See the topics to discuss and the documents worth preparing.</p>', '<strong>Zusammenfassung ansehen</strong><p>Sehen Sie die Gesprächsthemen und die Unterlagen, die Sie vorbereiten sollten.</p>'),
 '<strong>Zapisz PDF dla siebie</strong><p>Twoje odpowiedzi nie opuszczają przeglądarki.</p>': ('<strong>Save the PDF for yourself</strong><p>Your answers never leave your browser.</p>', '<strong>PDF für sich speichern</strong><p>Ihre Antworten verlassen Ihren Browser nicht.</p>'),
 '<strong>Porozmawiajmy, jeśli chcesz</strong><p>Z PDF-em rozmowa jest krótsza i konkretna.</p>': ('<strong>Let’s talk, if you like</strong><p>With the PDF, the conversation is shorter and to the point.</p>', '<strong>Sprechen wir, wenn Sie möchten</strong><p>Mit dem PDF ist das Gespräch kürzer und konkreter.</p>'),
 # o mnie
 'alt="Logo Magik przez Z: gwiazda z różdżką"': ('alt="Magik przez Z logo: a star with a wand"', 'alt="Logo von Magik przez Z: ein Stern mit Zauberstab"'),
 '<span class="chrome">Polisy prostym językiem.</span>': ('<span class="chrome">Insurance in plain language.</span>', '<span class="chrome">Versicherungen in klarer Sprache.</span>'),
 'Pomagam zrozumieć, co obejmuje polisa, jakich kosztów nie pokryje i kiedy ubezpieczyciel może odmówić wypłaty. Chcę, żebyś wiedział, za co płacisz.':
   ('I help you understand what a policy covers, which costs it will not pay and when the insurer may refuse a claim. I want you to know what you are paying for.',
    'Ich helfe Ihnen zu verstehen, was eine Police abdeckt, welche Kosten sie nicht übernimmt und wann der Versicherer die Leistung verweigern kann. Sie sollen wissen, wofür Sie bezahlen.'),
 '<strong>Najpierw potrzeby, potem produkt.</strong> Zaczynamy od tego, co naprawdę chcesz chronić.': ('<strong>Needs first, product second.</strong> We start with what you really want to protect.', '<strong>Erst der Bedarf, dann das Produkt.</strong> Wir beginnen mit dem, was Sie wirklich schützen möchten.'),
 '<strong>Zakres, limity i wyłączenia.</strong> Omawiamy je wprost, zanim cokolwiek podpiszesz.': ('<strong>Cover, limits and exclusions.</strong> We go through them plainly before you sign anything.', '<strong>Umfang, Grenzen und Ausschlüsse.</strong> Wir besprechen sie offen, bevor Sie etwas unterschreiben.'),
 '<strong>Bez presji.</strong> Mapa potrzeb jest Twoja, niezależnie od tego, czy zdecydujesz się na rozmowę.': ('<strong>No pressure.</strong> The Needs Map is yours, whether or not you decide to talk to me.', '<strong>Kein Druck.</strong> Die Bedarfskarte gehört Ihnen, ob Sie sich für ein Gespräch entscheiden oder nicht.'),
 # FAQ
 '>Przed startem<': ('>Before you start<', '>Vorab<'),
 'Częste <span class="chrome">pytania.</span>': ('Frequently asked <span class="chrome">questions.</span>', 'Häufige <span class="chrome">Fragen.</span>'),
 'Czy wynik jest ofertą ubezpieczenia?': ('Is the result an insurance offer?', 'Ist das Ergebnis ein Versicherungsangebot?'),
 'Nie. Mapa podpowiada, co warto omówić. Nie wylicza składki i nie rekomenduje produktów.': ('No. The map suggests what is worth discussing. It does not calculate a premium or recommend products.', 'Nein. Die Karte zeigt, was besprochen werden sollte. Sie berechnet keinen Beitrag und empfiehlt keine Produkte.'),
 'Czy muszę podać dane, żeby pobrać PDF?': ('Do I have to give my details to download the PDF?', 'Muss ich meine Daten angeben, um das PDF herunterzuladen?'),
 'Nie. Odpowiedzi są przeliczane na Twoim urządzeniu i nie są wysyłane. PDF zapisujesz u siebie.': ('No. Your answers are processed on your device and are not sent anywhere. You save the PDF yourself.', 'Nein. Ihre Antworten werden auf Ihrem Gerät verarbeitet und nicht übertragen. Das PDF speichern Sie selbst.'),
 'Czy mogę przygotować mapę dla firmy?': ('Can I prepare a map for my business?', 'Kann ich eine Karte für mein Unternehmen erstellen?'),
 'Tak. W sekcji „Biznes” zaznaczysz m.in. odpowiedzialność zarządu, zespół albo flotę.': ('Yes. In the business section you can tick things like management liability, your team or your fleet.', 'Ja. Im Bereich für Unternehmen können Sie unter anderem Managerhaftung, Mitarbeitende oder Fuhrpark ankreuzen.'),
 'Co dalej po pobraniu PDF-u?': ('What happens after I download the PDF?', 'Wie geht es nach dem Download des PDFs weiter?'),
 'Możesz przejrzeć go samodzielnie albo zabrać na rozmowę. Nic nie trafia do mnie automatycznie – to Ty decydujesz, czy i co mi pokażesz.': ('You can review it on your own or bring it to our conversation. Nothing reaches me automatically: you decide whether, and what, to show me.', 'Sie können es selbst durchsehen oder zum Gespräch mitbringen. Nichts erreicht mich automatisch – Sie entscheiden, ob und was Sie mir zeigen.'),
 # kontakt
 'Porozmawiajmy o Twojej <span class="chrome">ochronie.</span>': ('Let’s talk about <span class="chrome">your cover.</span>', 'Sprechen wir über <span class="chrome">Ihren Schutz.</span>'),
 'Zadzwoń lub napisz. Jeśli masz już PDF z Mapy potrzeb, weź go ze sobą – od razu przejdziemy do konkretów.': ('Call or write. If you already have the PDF from the Needs Map, bring it along and we can get straight to the point.', 'Rufen Sie an oder schreiben Sie mir. Wenn Sie das PDF aus der Bedarfskarte schon haben, bringen Sie es mit – dann kommen wir direkt zur Sache.'),
 '<span class="contact-kind">Zadzwoń</span>': ('<span class="contact-kind">Call</span>', '<span class="contact-kind">Anrufen</span>'),
 '<span class="contact-kind">Napisz</span>': ('<span class="contact-kind">Write</span>', '<span class="contact-kind">Schreiben</span>'),
 'Dane kontaktowe pojawią się tu wkrótce.': ('Contact details will appear here soon.', 'Kontaktdaten folgen in Kürze.'),
 # stopka
 'Nr wpisu w rejestrze pośredników ubezpieczeniowych KNF: ': ('Entry number in the KNF register of insurance intermediaries: ', 'Eintragsnummer im Vermittlerregister der polnischen Finanzaufsicht (KNF): '),
 '<span>NIP: </span>': ('<span>Tax ID (NIP): </span>', '<span>Steuernummer (NIP): </span>'),
 'aria-label="Moje social media"': ('aria-label="My social media"', 'aria-label="Meine sozialen Medien"'),
 'Wszystkie linki (Linktree)': ('All links (Linktree)', 'Alle Links (Linktree)'),
 'Treści na stronie mają charakter informacyjny i nie są ofertą w rozumieniu kodeksu cywilnego.': ('The content of this website is for information only and is not an offer within the meaning of the Polish Civil Code.', 'Die Inhalte dieser Website dienen nur der Information und sind kein Angebot im Sinne des polnischen Zivilgesetzbuchs.'),
 '↑ Wróć na górę': ('↑ Back to top', '↑ Nach oben'),
 # polityka prywatności
 '← Wróć na stronę główną': ('← Back to the home page', '← Zurück zur Startseite'),
 'Krótko: ta strona nie zbiera Twoich danych. Nie ma formularzy, kont, newslettera ani narzędzi śledzących.': ('In short: this website does not collect your data. There are no forms, accounts, newsletters or tracking tools.', 'Kurz gesagt: Diese Website erhebt keine Daten von Ihnen. Es gibt keine Formulare, Konten, Newsletter oder Tracking-Tools.'),
 '<h2>Mapa potrzeb</h2>': ('<h2>Needs Map</h2>', '<h2>Bedarfskarte</h2>'),
 'Odpowiedzi zaznaczone w Mapie potrzeb są przeliczane wyłącznie w Twojej przeglądarce. Nie są wysyłane na serwer ani zapisywane. Plik PDF powstaje na Twoim urządzeniu i to Ty decydujesz, czy komuś go pokażesz.':
   ('The answers you tick in the Needs Map are processed only in your browser. They are not sent to a server or stored. The PDF file is created on your device, and you decide whether to show it to anyone.',
    'Die Antworten, die Sie in der Bedarfskarte ankreuzen, werden ausschließlich in Ihrem Browser verarbeitet. Sie werden weder an einen Server gesendet noch gespeichert. Die PDF-Datei entsteht auf Ihrem Gerät, und Sie entscheiden, ob Sie sie jemandem zeigen.'),
 '<h2>Pliki cookie i pamięć przeglądarki</h2>': ('<h2>Cookies and browser storage</h2>', '<h2>Cookies und Browserspeicher</h2>'),
 'Strona nie używa plików cookie. Jeśli przełączysz motyw jasny/ciemny, Twój wybór zostanie zapamiętany w pamięci przeglądarki (localStorage) pod nazwą <code>magik-color-theme</code>. Nie zawiera on żadnych danych osobowych i możesz go usunąć, czyszcząc dane strony w przeglądarce.':
   ('This website does not use cookies. If you switch between light and dark mode, your choice is saved in your browser’s storage (localStorage) under the name <code>magik-color-theme</code>. It contains no personal data, and you can delete it by clearing the site data in your browser.',
    'Diese Website verwendet keine Cookies. Wenn Sie zwischen hellem und dunklem Modus wechseln, wird Ihre Wahl im Speicher Ihres Browsers (localStorage) unter dem Namen <code>magik-color-theme</code> gespeichert. Der Eintrag enthält keine personenbezogenen Daten, und Sie können ihn löschen, indem Sie die Websitedaten in Ihrem Browser entfernen.'),
 'Serwer, na którym działa strona, może automatycznie zapisywać techniczne informacje o połączeniu (np. adres IP i czas wizyty) w celu zapewnienia bezpieczeństwa i działania usługi. Nie wykorzystuję ich do analizy ani marketingu.':
   ('The server that hosts the website may automatically log technical connection details (for example your IP address and the time of your visit) to keep the service secure and running. I do not use them for analytics or marketing.',
    'Der Server, auf dem die Website läuft, kann technische Verbindungsdaten (z. B. IP-Adresse und Zeitpunkt des Besuchs) automatisch protokollieren, um Sicherheit und Betrieb des Dienstes zu gewährleisten. Ich nutze sie nicht für Analysen oder Marketing.'),
 '<h2>Kontakt telefoniczny i e-mailowy</h2>': ('<h2>Contact by phone and email</h2>', '<h2>Kontakt per Telefon und E-Mail</h2>'),
 'Jeśli zadzwonisz lub napiszesz, Twoje dane (np. numer telefonu, adres e-mail, treść wiadomości) będą przetwarzane tylko po to, żeby odpowiedzieć i ewentualnie przygotować rozmowę o ubezpieczeniu. Masz prawo dostępu do swoich danych, ich sprostowania, usunięcia oraz wniesienia skargi do Prezesa Urzędu Ochrony Danych Osobowych.':
   ('If you call or write to me, your data (for example your phone number, email address and the content of your message) will be processed only to reply to you and, if needed, to prepare a conversation about insurance. You have the right to access, correct and delete your data, and to lodge a complaint with the President of the Polish Personal Data Protection Office (UODO).',
    'Wenn Sie mich anrufen oder mir schreiben, werden Ihre Daten (z. B. Telefonnummer, E-Mail-Adresse, Inhalt der Nachricht) nur verarbeitet, um Ihnen zu antworten und gegebenenfalls ein Gespräch über Versicherungen vorzubereiten. Sie haben das Recht auf Auskunft, Berichtigung und Löschung Ihrer Daten sowie das Recht, Beschwerde beim Präsidenten des polnischen Amtes für den Schutz personenbezogener Daten (UODO) einzulegen.'),
 '<h2>Administrator i kontakt</h2>': ('<h2>Data controller and contact</h2>', '<h2>Verantwortlicher und Kontakt</h2>'),
 '<span>E-mail: </span>': ('<span>Email: </span>', '<span>E-Mail: </span>'),
 '<span>Telefon: </span>': ('<span>Phone: </span>', '<span>Telefon: </span>'),
 'Ostatnia aktualizacja: grudzień 2026.': ('Last updated: December 2026.', 'Zuletzt aktualisiert: Dezember 2026.'),
}

# Dopiski tylko w wersjach EN i DE.
NOTE_HERO = {
 'en': '<p class="lang-note">The Needs Map questionnaire is currently available in Polish only.</p>',
 'de': '<p class="lang-note">Der Fragebogen der Bedarfskarte ist derzeit nur auf Polnisch verfügbar.</p>',
}
NOTE_PRIVACY = {
 'en': '<p class="lang-note">This is a translation. If the versions differ, the Polish version prevails.</p>',
 'de': '<p class="lang-note">Dies ist eine Übersetzung. Bei Abweichungen gilt die polnische Fassung.</p>',
}

# Formularz kontaktowy i pasek z wezwaniem (landing, grudzień 2026)
T.update({
 'href="#kontakt">Zostaw numer, oddzwonię</a>': ('href="#kontakt">Leave your number, I&#39;ll call back</a>', 'href="#kontakt">Nummer hinterlassen, ich rufe zurück</a>'),
 '<strong>Nie wiesz, od czego zacząć?</strong> Zostaw numer. Oddzwonię i razem sprawdzimy, czego potrzebujesz.': ('<strong>Not sure where to start?</strong> Leave your number. I&#39;ll call you back and we&#39;ll work out together what you need.', '<strong>Sie wissen nicht, wo Sie anfangen sollen?</strong> Hinterlassen Sie Ihre Nummer. Ich rufe zurück und wir klären gemeinsam, was Sie brauchen.'),
 'href="#kontakt">Zostaw kontakt</a>': ('href="#kontakt">Leave your details</a>', 'href="#kontakt">Kontakt hinterlassen</a>'),
 '<h3>Zostaw kontakt</h3>': ('<h3>Leave your details</h3>', '<h3>Kontakt hinterlassen</h3>'),
 'Zostaw numer i e-mail. Oddzwonię, umówimy krótką, bezpłatną rozmowę i sprawdzimy, co warto ubezpieczyć.': ('Leave your number and email. I&#39;ll call you back, we&#39;ll arrange a short, free conversation and check what is worth insuring.', 'Hinterlassen Sie Nummer und E-Mail. Ich rufe zurück, wir vereinbaren ein kurzes, kostenloses Gespräch und prüfen, was sich zu versichern lohnt.'),
 'Rozmowa jest bezpłatna i do niczego nie zobowiązuje.': ('The conversation is free and without obligation.', 'Das Gespräch ist kostenlos und unverbindlich.'),
 'Jeśli masz PDF z Mapy potrzeb, weź go ze sobą.': ('If you have a PDF from the Needs Map, bring it along.', 'Wenn Sie ein PDF aus der Bedarfskarte haben, bringen Sie es mit.'),
 'Wolisz od razu? Zadzwoń albo napisz.': ('Prefer to talk right away? Call or write.', 'Lieber sofort? Rufen Sie an oder schreiben Sie.'),
 'Pola z gwiazdką są wymagane.': ('Fields marked with an asterisk are required.', 'Mit Sternchen markierte Felder sind Pflichtfelder.'),
 '>Imię *</label>': ('>First name *</label>', '>Vorname *</label>'),
 '>Telefon *</label>': ('>Phone *</label>', '>Telefon *</label>'),
 'placeholder="np. 600 100 200"': ('placeholder="e.g. +48 600 100 200"', 'placeholder="z. B. +48 600 100 200"'),
 'placeholder="np. jan@poczta.pl"': ('placeholder="e.g. john@mail.com"', 'placeholder="z. B. max@mail.de"'),
 '>Czego dotyczy rozmowa?</label>': ('>What would you like to talk about?</label>', '>Worum soll es gehen?</label>'),
 '<option value="">Jeszcze nie wiem</option>': ('<option value="">Not sure yet</option>', '<option value="">Weiß ich noch nicht</option>'),
 '<option>Życie i zdrowie</option>': ('<option>Life and health</option>', '<option>Leben und Gesundheit</option>'),
 '<option>Dom i mieszkanie</option>': ('<option>Home</option>', '<option>Haus und Wohnung</option>'),
 '<option>Samochód</option>': ('<option>Car</option>', '<option>Auto</option>'),
 '<option>Podróże</option>': ('<option>Travel</option>', '<option>Reisen</option>'),
 '<option>Firma i zarząd</option>': ('<option>Business and management</option>', '<option>Unternehmen und Geschäftsführung</option>'),
 '<option>OC zawodowe</option>': ('<option>Professional liability</option>', '<option>Berufshaftpflicht</option>'),
 '>Strona www</label>': ('>Website</label>', '>Webseite</label>'),
 'Zgadzam się na kontakt telefoniczny i mailowy w sprawie ubezpieczeń na podany numer i adres. Zgodę mogę wycofać w każdej chwili. *': ('I agree to be contacted by phone and email about insurance at the number and address given. I can withdraw my consent at any time. *', 'Ich bin mit einer Kontaktaufnahme per Telefon und E-Mail zu Versicherungsfragen unter der angegebenen Nummer und Adresse einverstanden. Ich kann die Einwilligung jederzeit widerrufen. *'),
 'Chcę dostawać mailem porady o ubezpieczeniach (mniej więcej raz w tygodniu). Mogę się wypisać jednym kliknięciem.': ('I would like to receive insurance tips by email (about once a week). I can unsubscribe with one click.', 'Ich möchte Versicherungstipps per E-Mail erhalten (etwa einmal pro Woche). Abmelden mit einem Klick.'),
 'Administratorem danych jest Marcel Mazik. Dane służą tylko do kontaktu w Twojej sprawie. Szczegóły i Twoje prawa: ': ('The data controller is Marcel Mazik. Your data is used only to contact you about your enquiry. Details and your rights: ', 'Verantwortlich für die Daten ist Marcel Mazik. Die Daten dienen nur der Kontaktaufnahme zu Ihrem Anliegen. Details und Ihre Rechte: '),
 '#formularz">polityka prywatności</a>': ('#formularz">privacy policy</a>', '#formularz">Datenschutzerklärung</a>'),
 '>Wyślij, oddzwonię</button>': ('>Send, I&#39;ll call back</button>', '>Senden, ich rufe zurück</button>'),
 # polityka prywatności
 'Jak strona Magik przez Z traktuje Twoje dane: formularz kontaktowy tylko za Twoją zgodą, bez śledzenia, Mapa potrzeb działa na Twoim urządzeniu.': ('How the Magik przez Z website handles your data: contact form only with your consent, no tracking, the Needs Map runs on your device.', 'Wie die Website Magik przez Z mit Ihren Daten umgeht: Kontaktformular nur mit Ihrer Einwilligung, kein Tracking, die Bedarfskarte läuft auf Ihrem Gerät.'),
 'Krótko: strona zbiera Twoje dane tylko wtedy, gdy wyślesz formularz zapisu na poradnik i zaznaczysz zgodę. Nie ma kont ani narzędzi śledzących. Odpowiedzi z Mapy potrzeb i analiz zostają na Twoim urządzeniu.': ('In short: the website collects your data only when you send the sign-up form for the guide and tick the consent. There are no accounts and no tracking tools. Your answers in the Needs Map and the analyses stay on your device.', 'Kurz gesagt: Die Website erhebt Ihre Daten nur, wenn Sie das Anmeldeformular für den Ratgeber absenden und die Einwilligung ankreuzen. Es gibt keine Konten und keine Tracking-Tools. Ihre Antworten in der Bedarfskarte und den Analysen bleiben auf Ihrem Gerät.'),
 '<h2 id="formularz">Formularz zapisu na poradnik</h2>': ('<h2 id="formularz">Guide sign-up form</h2>', '<h2 id="formularz">Anmeldeformular für den Ratgeber</h2>'),
 'Jeśli wyślesz formularz zapisu na poradnik, przetwarzam Twoje imię, nazwisko, adres e-mail, numer telefonu oraz informację o udzielonej zgodzie.': ('If you send the sign-up form for the guide, I process your first name, last name, email address, phone number and a record of your consent.', 'Wenn Sie das Anmeldeformular für den Ratgeber absenden, verarbeite ich Ihren Vornamen, Nachnamen, Ihre E-Mail-Adresse, Ihre Telefonnummer und die erteilte Einwilligung.'),
 '<strong>Cel:</strong> wysłanie poradnika PDF i porad o ubezpieczeniach e-mailem (mniej więcej raz w tygodniu). Także kontakt telefoniczny w sprawie ubezpieczeń.': ('<strong>Purpose:</strong> sending the PDF guide and insurance tips by email (about once a week). Also contacting you by phone about insurance.', '<strong>Zweck:</strong> Versand des PDF-Ratgebers und von Versicherungstipps per E-Mail (etwa einmal pro Woche). Außerdem Anrufe zu Versicherungsfragen.'),
 '<strong>Podstawa:</strong> Twoja zgoda (art. 6 ust. 1 lit. a RODO), a jeśli poprosisz o ofertę, także działania na Twoje żądanie przed ewentualnym zawarciem umowy (art. 6 ust. 1 lit. b RODO).': ('<strong>Legal basis:</strong> your consent (Art. 6(1)(a) GDPR) and, if you ask for an offer, steps taken at your request before a possible contract (Art. 6(1)(b) GDPR).', '<strong>Rechtsgrundlage:</strong> Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO) und, wenn Sie ein Angebot anfragen, Maßnahmen auf Ihre Anfrage vor einem möglichen Vertragsabschluss (Art. 6 Abs. 1 lit. b DSGVO).'),
 '<strong>Jak długo:</strong> do czasu wycofania zgody. Jeśli zawrzemy umowę, dane przechowuję przez okres wymagany przepisami.': ('<strong>How long:</strong> until you withdraw your consent. If we sign a contract, I keep the data for as long as the law requires.', '<strong>Wie lange:</strong> bis Sie Ihre Einwilligung widerrufen. Wenn wir einen Vertrag schließen, bewahre ich die Daten so lange auf, wie es gesetzlich vorgeschrieben ist.'),
 '<strong>Kto jeszcze ma dostęp:</strong> dane są zapisywane w serwisie MailerLite (UAB „MailerLite”, Litwa), który przechowuje je w moim imieniu i na moje polecenie.': ('<strong>Who else has access:</strong> the data is stored in MailerLite (UAB “MailerLite”, Lithuania), which keeps it on my behalf and on my instructions.', '<strong>Wer noch Zugriff hat:</strong> Die Daten werden bei MailerLite (UAB „MailerLite“, Litauen) gespeichert, das sie in meinem Auftrag und nach meinen Weisungen aufbewahrt.'),
 '<strong>Twoje prawa:</strong> możesz w każdej chwili wycofać zgodę (bez wpływu na to, co działo się wcześniej), poprosić o dostęp do danych, ich poprawienie, usunięcie lub ograniczenie przetwarzania, przeniesienie danych oraz złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych. Z porad mailowych wypiszesz się jednym kliknięciem w każdej wiadomości.': ('<strong>Your rights:</strong> you can withdraw your consent at any time (this does not affect anything done before), ask for access to your data, its correction, deletion or restriction, data portability, and lodge a complaint with the Polish data protection authority (UODO). You can unsubscribe from the email tips with one click in every message.', '<strong>Ihre Rechte:</strong> Sie können Ihre Einwilligung jederzeit widerrufen (ohne Auswirkung auf das, was vorher geschah), Auskunft, Berichtigung, Löschung oder Einschränkung der Verarbeitung sowie Datenübertragbarkeit verlangen und sich bei der polnischen Datenschutzbehörde (UODO) beschweren. Von den E-Mail-Tipps melden Sie sich mit einem Klick in jeder Nachricht ab.'),
 'Podanie danych jest dobrowolne, ale bez imienia, nazwiska, adresu e-mail, numeru telefonu i zgody nie mogę wysłać poradnika.': ('Providing your data is voluntary, but without your first name, last name, email address, phone number and consent I cannot send you the guide.', 'Die Angabe der Daten ist freiwillig, aber ohne Vornamen, Nachnamen, E-Mail-Adresse, Telefonnummer und Einwilligung kann ich Ihnen den Ratgeber nicht senden.'),
 '<h2>Kontakt telefoniczny i e-mailowy poza formularzem</h2>': ('<h2>Contact by phone and email outside the form</h2>', '<h2>Kontakt per Telefon und E-Mail außerhalb des Formulars</h2>'),
})

def switcher(page, lang, cls):
    here = DIRS[lang]
    up = '../' if here else ''
    links = []
    for code in ('pl', 'en', 'de'):
        href = up + DIRS[code] + PAGES[page][code]
        cur = ' aria-current="true"' if code == lang else ''
        links.append(f'<a href="{href}" lang="{code}" hreflang="{code}"{cur}>{code.upper()}</a>')
    if 'lang-switch-m' in cls:  # wersja w rozwijanym menu na telefonie
        return f'<div class="{cls}" role="group" aria-label="{SWITCH_LABEL[lang]}">' + ''.join(links) + '</div>'
    return f'<nav class="{cls}" aria-label="{SWITCH_LABEL[lang]}">' + ''.join(links) + '</nav>'

def fill_switchers(html, page, lang):
    html = re.sub(r'<!--jezyki-->.*?<!--/jezyki-->', lambda m: '<!--jezyki-->' + switcher(page, lang, 'lang-switch') + '<!--/jezyki-->', html, flags=re.S)
    html = re.sub(r'<!--jezyki-m-->.*?<!--/jezyki-m-->', lambda m: '<!--jezyki-m-->' + switcher(page, lang, 'lang-switch lang-switch-m') + '<!--/jezyki-m-->', html, flags=re.S)
    return html

def translate(html, page, lang):
    i = 0 if lang == 'en' else 1
    for pl in sorted(T, key=len, reverse=True):
        html = html.replace(pl, T[pl][i])
    html = html.replace('<html lang="pl">', f'<html lang="{lang}">')
    html = html.replace('content="pl_PL"', f'content="{LOCALE[lang]}"')
    # ścieżki: strona leży w podfolderze
    html = re.sub(r'(href|src)="(assets/|kalkulator/|analiza/)', r'\1="../\2', html)
    html = html.replace('href="polityka-prywatnosci.html"', f'href="{PAGES["polityka-prywatnosci.html"][lang]}"')
    if page == 'index.html':
        html = html.replace('</div>\n      </div>\n      <div class="hero-scene">', '</div>\n        ' + NOTE_HERO[lang] + '\n      </div>\n      <div class="hero-scene">', 1)
    else:
        html = re.sub(r'(<p class="intro">.*?</p>)', lambda m: m.group(1) + '\n    ' + NOTE_PRIVACY[lang], html, count=1, flags=re.S)
    return html

POLISH = re.compile(r'[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]')

def leftovers(html):
    body = re.sub(r'<!--.*?-->', '', html, flags=re.S)
    body = re.sub(r'<(script|style)\b.*?</\1>', '', body, flags=re.S)
    bad = []
    for line in body.splitlines():
        text = re.sub(r'<[^>]+>', ' ', line)
        attrs = ' '.join(re.findall(r'(?:alt|title|aria-label|content)="([^"]*)"', line))
        if POLISH.search(text) or POLISH.search(attrs):
            bad.append(line.strip()[:160])
    return bad

def main():
    problems = 0
    for page in PAGES:
        src = (ROOT / page).read_text(encoding='utf-8')
        (ROOT / page).write_text(fill_switchers(src, page, 'pl'), encoding='utf-8')
        src = (ROOT / page).read_text(encoding='utf-8')
        for lang in ('en', 'de'):
            out = translate(fill_switchers(src, page, lang), page, lang)
            bad = [b for b in leftovers(out) if 'magik przez z' not in b.lower() or POLISH.search(b.lower().replace('magik przez z', ''))]
            # nazwa marki i polski napis na kartce awatara to nie błąd
            bad = [b for b in bad if not re.fullmatch(r'.*(Magik przez Z|magikprzezz).*', b) or POLISH.search(re.sub(r'Magik przez Z|magikprzezz', '', b))]
            if bad:
                problems += len(bad)
                print(f'\n[{lang}] {page}: brak tłumaczenia dla:')
                for b in bad: print('  ', b)
            path = ROOT / DIRS[lang] / PAGES[page][lang]
            path.parent.mkdir(exist_ok=True)
            path.write_text(out, encoding='utf-8')
    if problems:
        print(f'\nUzupełnij słownik T ({problems} miejsc) i uruchom ponownie.')
        sys.exit(1)
    print('Gotowe: en/ i de/ zaktualizowane.')

if __name__ == '__main__':
    main()
