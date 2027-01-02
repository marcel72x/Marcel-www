#!/usr/bin/env python3
"""Buduje wersję strony jako landing page w folderze landing/.

Obecna strona (index.html w głównym folderze) zostaje bez zmian i jest źródłem.
Landing to osobna, kompletna kopia: własne assets/, analizy i polityka prywatności,
więc folder landing/ można wgrać na serwer osobno (do podfolderu albo do głównego katalogu
domeny) i nie nadpisze plików obecnej strony.

Różnice względem obecnej strony:
  - bez Mapy potrzeb i przełącznika języków,
  - przyciski „Umów wizytę” zamiast „Otwórz Mapę potrzeb”,
  - na końcu sekcja „Umów wizytę” z formularzem (wysyłka przez kontakt.php na serwerze),
  - po wysłaniu przejście na dziekuje.html (widać w statystykach serwera jako odsłony).

Po zmianach w index.html, assets/ lub analiza/ uruchom:  python3 narzedzia/landing.py
"""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'landing'
SRC = ROOT / 'narzedzia' / 'landing-zrodlo'   # pliki tylko dla landingu (formularz, PHP, CSS, podziękowanie)

def podmien(tekst, stare, nowe, plik):
    if tekst.count(stare) != 1:
        sys.exit(f'{plik}: nie znalazłem dokładnie jednego miejsca:\n  {stare[:120]}')
    return tekst.replace(stare, nowe)

def kopiuj():
    for nazwa in ['assets', 'analiza']:
        cel = OUT / nazwa
        if cel.exists():
            shutil.rmtree(cel)
        shutil.copytree(ROOT / nazwa, cel)
    # Pliki tylko dla landingu nadpisują kopie ze wspólnych assets.
    shutil.copy(SRC / 'formularz.js', OUT / 'assets/js/formularz.js')
    shutil.copy(SRC / 'landing.css', OUT / 'assets/css/landing.css')
    shutil.copy(SRC / 'kontakt.php', OUT / 'kontakt.php')
    shutil.copy(SRC / 'dziekuje.html', OUT / 'dziekuje.html')
    # Pliki, których landing nie używa.
    for zbedny in ['assets/js/needs-pdf.js.bak']:
        (OUT / zbedny).unlink(missing_ok=True)

FORMULARZ = '''    <section class="wrap contact lp-wizyta" id="umow-wizyte" aria-labelledby="contact-title">
      <div class="contact-card reveal kontakt-z-formularzem lp-wizyta-karta">
        <div class="lp-wizyta-opis">
          <h2 id="contact-title">Porozmawiajmy o Twojej <span class="chrome">ochronie.</span></h2>
          <p>Wypełnij formularz. Oddzwonię i ustalimy termin, który Ci pasuje. Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.</p>
          <ol class="lp-wizyta-kroki"><li>Wysyłasz formularz.</li><li>Oddzwaniam i ustalamy termin.</li><li>Rozmawiamy o tym, co chcesz chronić.</li></ol>
        </div>
        <!-- Pola formularza według Marcela (2027-01-02): imię, gdzie się poznaliśmy, jakie ubezpieczenie, telefon, e-mail, jedna zgoda. -->
        <form class="lead-form" id="lead-form" novalidate aria-labelledby="contact-title" action="kontakt.php" method="post" data-tryb="adres" data-adres="kontakt.php" data-dziekuje="dziekuje.html" data-ok="Dziękuję! Oddzwonię, żeby ustalić termin.">
          <label for="lead-imie">Imię</label>
          <input class="lead-pole" id="lead-imie" name="imie" type="text" autocomplete="given-name" required maxlength="60">
          <fieldset class="lead-wybor">
            <legend>Gdzie się poznaliśmy?</legend>
            <label><input type="radio" name="poznanie" value="online" required> <span>Online</span></label>
            <label><input type="radio" name="poznanie" value="miasto" required> <span>Na mieście</span></label>
          </fieldset>
          <label for="lead-ubezpieczenie">Jakie ubezpieczenie chcesz kupić?</label>
          <textarea class="lead-pole" id="lead-ubezpieczenie" name="ubezpieczenie" rows="3" required maxlength="1000"></textarea>
          <label for="lead-telefon">Numer telefonu</label>
          <input class="lead-pole" id="lead-telefon" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20">
          <label for="lead-email">E-mail</label>
          <input class="lead-pole" id="lead-email" name="email" type="email" autocomplete="email" required maxlength="120">
          <div class="lead-miodek" aria-hidden="true"><label for="lead-www">Strona www</label><input id="lead-www" name="www" type="text" tabindex="-1" autocomplete="off"></div>
          <label class="lead-zgoda"><input type="checkbox" name="zgoda" id="lead-zgoda" required> <span>Zgadzam się na kontakt e-mailem i telefonem w sprawie ubezpieczeń oraz na przetwarzanie moich <a href="polityka-prywatnosci.html#wizyta">danych osobowych</a>.</span></label>
          <button class="btn primary lead-wyslij" type="submit">Umów wizytę</button>
          <p class="lead-status" id="lead-status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>'''

# Co obejmuje każdy obszar: krótka lista pod opisem kafelka (Marcel 2026-12-29: strona zrobiła się pusta).
ZAKRES = {  # 43 tematy razem, na podstawie pytań z APK Marcela: 9 + 10 + 8 + 7 + 6 + 3
    'zycie': ['Zabezpieczenie kredytu hipotecznego.',
              'Pieniądze dla dzieci i rodziny, gdy Ciebie zabraknie.',
              'Ochrona dla osób aktywnych sportowo.',
              'Poważne zachorowanie: nowotwór, udar, zawał.',
              'Inwalidztwo i trwała niezdolność do pracy.',
              'Pobyt w szpitalu.',
              'Świadczenia rodzinne, np. po śmierci rodzica, małżonka lub dziecka.',
              'Odkładanie pieniędzy na emeryturę i marzenia.',
              'Zwrot części składek po zakończeniu polisy.'],
    'dom': ['Mury, dach, okna i stałe elementy.',
            'Wyposażenie: meble, sprzęt, ubrania.',
            'Kradzież z włamaniem i dewastacja.',
            'Powódź i zalanie.',
            'Mieszkanie lub dom na wynajem.',
            'Zabudowa szeregowa i bliźniak.',
            'Nieruchomość z kredytem hipotecznym.',
            'Dom, który często stoi pusty.',
            'OC w życiu prywatnym: zalanie sąsiada, szkoda zrobiona przez dziecko lub psa.',
            'Assistance: hydraulik, elektryk, ślusarz, a także lekarz.'],
    'mobilnosc': ['Obowiązkowe OC za szkody wyrządzone innym.',
                  'Autocasco: grad, spadające drzewo, stłuczka z Twojej winy.',
                  'Kradzież auta.',
                  'Auto parkowane na ulicy.',
                  'Częste i dalekie trasy.',
                  'Assistance: awaria, holowanie, brak paliwa.',
                  'NNW kierowcy i pasażerów.',
                  'Dodatki: szyby, opony, kluczyki, auto zastępcze, GAP, zielona karta.'],
    'podroze': ['Koszty leczenia za granicą.',
                'Pomoc medyczna i transport po wypadku.',
                'Uszczerbek na zdrowiu w podróży.',
                'Choroby przewlekłe, ciąża i seniorzy.',
                'Sporty, także niebezpieczne: narty, nurkowanie.',
                'OC w podróży, gdy uszkodzisz czyjeś mienie lub zdrowie.',
                'Rezygnacja z wyjazdu i zwrot kosztów.'],
    'firma': ['OC działalności za szkody wyrządzone innym.',
              'Budynki firmowe i maszyny.',
              'Wyposażenie: komputery, meble, sprzęt.',
              'Pojazdy firmowe.',
              'Atak hakerski na systemy firmy.',
              'D&amp;O, czyli ochrona członków zarządu.'],
    'oc-zawodowe': ['Błąd lub zaniedbanie w pracy.',
                    'Czyste straty finansowe klienta.',
                    'Czynności sprzed zawarcia polisy i zgłoszenia po jej końcu.'],
}

def dopisz_zakres(s, p):
    # Zamiast „100% odpowiedzi zostaje tylko dla Ciebie” (na landingu nie ma ankiety, Marcel 2026-12-29).
    s, n = re.subn(r'<div class="stat reveal"><strong><span data-licz="100">100</span>%</strong><p>[^<]*</p></div>', '<div class="stat reveal"><strong data-licz="1">1</strong><p>osoba do wszystkich Twoich ubezpieczeń.</p></div>', s, count=1)
    if not n:
        sys.exit(f'{p}: nie znalazłem liczby 100%')
    razem = sum(len(v) for v in ZAKRES.values())
    s = podmien(s, '<strong data-licz="43">43</strong>', f'<strong data-licz="{razem}">{razem}</strong>', p)
    for id_, punkty in ZAKRES.items():
        lista = '\n          <ul class="lp-zakres">' + ''.join(f'<li>{t}</li>' for t in punkty) + '</ul>'
        s, n = re.subn(rf'(<article class="card reveal" id="{id_}">.*?</p>)', lambda m: m.group(1) + lista, s, count=1, flags=re.S)
        if not n:
            sys.exit(f'{p}: nie znalazłem kafelka {id_}')
    return s

def zbuduj_index():
    p = 'index.html'
    s = (ROOT / p).read_text(encoding='utf-8')
    zmiany = [
        ('<title>Magik przez Z | Sprawdź, co warto ubezpieczyć</title>', '<title>magikprzezz.pl | Umów bezpłatną rozmowę o ubezpieczeniu</title>'),
        ('content="Ubezpieczenia z Marcelem Mazikiem. Sprawdź, co warto ubezpieczyć, pobierz bezpłatną Mapę potrzeb w PDF i porozmawiaj o swojej ochronie."',
         'content="Ubezpieczenia z Marcelem Mazikiem. Sprawdź, co warto ubezpieczyć, i umów bezpłatną rozmowę o swojej ochronie."'),
        ('content="Wybierz swoje obszary, odpowiedz na pytania i pobierz bezpłatną Mapę potrzeb w PDF. Bez rejestracji i podawania danych."',
         'content="Życie, dom, samochód, podróże, firma i OC zawodowe. Umów bezpłatną rozmowę o swojej ochronie."'),
        ('  <script defer src="assets/js/efekty.js"></script>\n',
         '  <script defer src="assets/js/efekty.js"></script>\n  <script defer src="assets/js/formularz.js"></script>\n  <link rel="stylesheet" href="assets/css/landing.css">\n'),
        ('<a href="#mapa-potrzeb">Mapa potrzeb</a><a href="#ochrona">Obszary ochrony</a><a href="#o-mnie">O mnie</a><a href="#faq">Pytania</a><a href="#kontakt">Kontakt</a><a href="polityka-prywatnosci.html">Polityka prywatności</a></nav>\n      <div class="top-tools">',
         '<a href="#ochrona">Obszary ochrony</a><a href="#o-mnie">O mnie</a><a href="#umow-wizyte">Umów wizytę</a></nav>\n      <div class="top-tools">'),
        ('<p class="intro">Wybierz swoje obszary, odpowiedz na pytania i pobierz listę tematów, które warto omówić przed wyborem polisy.</p>',
         '<p class="intro">Pomagam dobrać ubezpieczenie do tego, co naprawdę chcesz chronić. Sprawdź swoje obszary i umów bezpłatną rozmowę.</p>'),
        # Pierwszy ekran bez przycisków (Marcel 2026-12-28).
        ('''        <div class="actions hero-actions">
          <a class="btn primary" href="kalkulator/index.html">Otwórz Mapę potrzeb</a>
          <a class="btn secondary" href="#kontakt">Porozmawiajmy</a>
        </div>
''', ''),
        ('aria-label="Mapa potrzeb w liczbach"', 'aria-label="W liczbach"'),
        ('''    <section id="mapa-potrzeb" class="wrap" aria-labelledby="map-title">''', '''    <section id="jak-to-dziala" class="wrap" aria-labelledby="map-title">'''),
        ('''<h2 id="map-title">Odpowiedz na kilka prostych pytań <span class="chrome">i dowiedz się, czego potrzebujesz.</span></h2>
          <div class="actions"><a class="btn primary" href="kalkulator/index.html">Otwórz Mapę potrzeb</a></div>''',
         '''<h2 id="map-title">Od pierwszego pytania <span class="chrome">do dobrej polisy.</span></h2>
          <div class="actions"><a class="btn primary" href="#umow-wizyte">Umów wizytę</a></div>'''),
        ('''<li><div><strong>Zaznacz, co Cię dotyczy</strong><p>Możesz pominąć każde pytanie.</p></div></li>
          <li><div><strong>Sprawdź podsumowanie</strong><p>Zobacz tematy do rozmowy i dokumenty, które warto przygotować.</p></div></li>
          <li><div><strong>Zapisz PDF dla siebie</strong><p>Twoje odpowiedzi nie opuszczają przeglądarki.</p></div></li>
          <li><div><strong>Porozmawiajmy, jeśli chcesz</strong><p>Z PDF-em rozmowa jest krótsza i konkretna.</p></div></li>''',
         '''<li><div><strong>Wybierz obszar</strong><p>Życie, dom, samochód, podróże, firma albo OC zawodowe.</p></div></li>
          <li><div><strong>Odpowiedz na kilka pytań</strong><p>Jeśli chcesz, zapisz odpowiedzi w PDF. Zostają tylko u Ciebie.</p></div></li>
          <li><div><strong>Umów wizytę</strong><p>Zostaw imię i telefon na dole strony, a oddzwonię.</p></div></li>
          <li><div><strong>Dostajesz propozycję</strong><p>Omawiamy zakres, limity i wyłączenia, zanim cokolwiek podpiszesz.</p></div></li>'''),
        ('<li><strong>Bez presji.</strong> Mapa potrzeb jest Twoja, niezależnie od tego, czy zdecydujesz się na rozmowę.</li>',
         '<li><strong>Bez presji.</strong> Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.</li>'),
    ]
    for a, b in zmiany:
        s = podmien(s, a, b, p)
    # Bez przełącznika języków (landing jest tylko po polsku).
    s, n = re.subn(r'<!--jezyki-->.*?<!--/jezyki-->', '', s, flags=re.S)
    s, m = re.subn(r'<!--jezyki-m-->.*?<!--/jezyki-m-->', '', s, flags=re.S)
    if not n or not m:
        sys.exit('index.html: nie znalazłem przełącznika języków')
    # Kafelki bez linków „Pytania o…” (Marcel 2026-12-28).
    s, n = re.subn(r'\n\s*<a class="area-link" href="analiza/[^"]+">Pytania o[^<]*</a>', '', s)
    if n != 6:
        sys.exit(f'index.html: oczekiwałem 6 linków „Pytania o…”, jest {n}')
    # Bez skrótów w górnym pasku, nic do klikania poza przełącznikiem motywu (Marcel 2026-12-29).
    s, n = re.subn(r'<nav class="wide-nav"[^>]*>.*?</nav>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem górnego menu')
    # Bez rozwijanego menu (Marcel 2026-12-28); w prawym górnym rogu zostaje tylko przełącznik motywu.
    s, n = re.subn(r'\s*<details class="mobile-nav">.*?</details>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem rozwijanego menu')
    # „Wróć na górę” jako zwykły link w linii z FAQ i polityką, bez przycisku (Marcel 2026-12-29).
    s, n = re.subn(r'\s*<p class="to-top-row[^"]*"><a class="btn secondary to-top" href="#gora">[^<]*</a></p>', '', s, count=1)
    if not n:
        sys.exit('index.html: nie znalazłem przycisku Wróć na górę')
    # Polityka prywatności jako zwykły podkreślony link na dole, nad wierszem z rokiem.
    s = podmien(s, '    <small>© <span data-rok>', '    <p class="lp-polityka"><a href="o-mnie.html">O mnie</a><a href="pytania.html">FAQ</a><a href="polityka-prywatnosci.html">Polityka prywatności</a><a href="#gora">Wróć na górę</a></p>\n    <small>© <span data-rok>', p)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\s*', '', s)
    # Poprawki wizualne z listy Marcela (2026-12-29): jeden przycisk na pierwszym ekranie, kontakt w stopce.
    s = podmien(s, 'Sprawdź swoje obszary i umów bezpłatną rozmowę.</p>\n      </div>',
                'Sprawdź swoje obszary i umów bezpłatną rozmowę.</p>\n        <p class="lp-hero-cta"><a class="btn primary" href="#umow-wizyte">Umów wizytę</a></p>\n      </div>', p)
    s = podmien(s, '    <p class="lp-polityka"><a href="o-mnie.html">',
                '    <p class="lp-kontakt"><a data-dane="telefon" href="tel:+48664604320">+48 664 604 320</a><a data-dane="email" href="mailto:marcelmazik@gmail.com">marcelmazik@gmail.com</a></p>\n    <p class="lp-polityka"><a href="o-mnie.html">', p)
    # Bez sekcji „Jak to działa” (Marcel 2026-12-29).
    s, n = re.subn(r'\s*<section id="jak-to-dziala".*?</section>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem sekcji Jak to działa')
    # Różdżka przechodzi z „O mnie” obok zdania „Najpierw zrozum…” (Marcel 2026-12-29).
    s, n = re.subn(r'\s*<div class="about-photo reveal">.*?</div>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem różdżki w O mnie')
    s = podmien(s, '<div class="manifest-pin">', '<div class="manifest-pin">\n        <img class="lp-rozdzka" src="assets/img/logo-duze.webp" width="1024" height="1024" alt="" aria-hidden="true">', p)
    # „O mnie” na osobnej stronie o-mnie.html, link w stopce przed FAQ (Marcel 2026-12-29).
    s, n = re.subn(r'\s*<section id="o-mnie" class="wrap about".*?</section>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem sekcji O mnie')
    s = dopisz_zakres(s, p)
    # Częste pytania na osobnej stronie pytania.html, link na dole (Marcel 2026-12-29).
    s, n = re.subn(r'\s*<section class="wrap v28-faq" id="faq".*?</section>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem sekcji FAQ')
    # Sekcja kontaktu na końcu staje się „Umów wizytę” z formularzem.
    s, n = re.subn(r'    <section class="wrap contact" id="kontakt".*?</section>', FORMULARZ, s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem sekcji kontakt')
    # Motto z różdżką stoi między liczbami a „Co chcesz zabezpieczyć?” (Marcel 2026-12-29).
    m = re.search(r'\n    <section class="manifest".*?</section>\n', s, flags=re.S)
    if not m:
        sys.exit('index.html: nie znalazłem motta')
    s = s[:m.start()] + '\n' + s[m.end():]
    s, n = re.subn(r'(<section class="wrap stats".*?</section>\n)', lambda x: x.group(1) + m.group(0), s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem liczb')
    for zostalo in ['kalkulator/', 'Mapa potrzeb', 'Mapę potrzeb', 'Mapy potrzeb', 'en/index.html', 'de/index.html']:
        if zostalo in s:
            sys.exit(f'landing/index.html: zostało „{zostalo}”, popraw zmiany w narzedzia/landing.py')
    (OUT / 'index.html').write_text(s, encoding='utf-8')

def zbuduj_polityke():
    p = 'polityka-prywatnosci.html'
    s = (ROOT / p).read_text(encoding='utf-8')
    s = re.sub(r'<!--jezyki-->.*?<!--/jezyki-->', '', s, flags=re.S)
    s = re.sub(r'<!--jezyki-m-->.*?<!--/jezyki-m-->', '', s, flags=re.S)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\s*', '', s)
    s = podmien(s, '<link rel="stylesheet" href="assets/css/odswiezenie.css">', '<link rel="stylesheet" href="assets/css/odswiezenie.css">\n  <link rel="stylesheet" href="assets/css/landing.css">', p)
    # Bez przycisków: „Wróć na stronę główną” i „Wróć na górę” jako podkreślone napisy na dole (Marcel 2026-12-29).
    s = re.sub(r'\s*<a class="btn primary back-btn" href="index.html">[^<]*</a>', '', s, count=1)
    s, n = re.subn(r'<div class="legal-nav">.*?</div>', '<p class="lp-polityka lp-dol"><a href="index.html">Wróć na stronę główną</a></p>', s, count=1, flags=re.S)
    if not n:
        sys.exit('polityka-prywatnosci.html: nie znalazłem przycisków na dole')
    s = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Jak strona magikprzezz.pl traktuje Twoje dane: formularz „Umów wizytę” tylko za Twoją zgodą, bez śledzenia i plików cookie.">', s, count=1)
    s = s.replace('<title>Polityka prywatności | Magik przez Z</title>', '<title>Polityka prywatności | magikprzezz.pl</title>')
    s = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">Krótko: strona zbiera Twoje dane tylko wtedy, gdy wyślesz formularz „Umów wizytę” i zaznaczysz zgodę. Nie ma kont ani narzędzi śledzących.</p>', s, count=1, flags=re.S)
    # Pytania przy obszarach nie są już linkowane z landingu, więc bez tej sekcji.
    s = re.sub(r'\s*<h2>Mapa potrzeb</h2>\s*<p>.*?</p>', '', s, count=1, flags=re.S)
    wizyta = '''<h2 id="wizyta">Formularz „Umów wizytę”</h2>
    <p>Jeśli wyślesz formularz, przetwarzam Twoje imię, informację, gdzie się poznaliśmy, i jakie ubezpieczenie Cię interesuje, numer telefonu, adres e-mail oraz informację o udzielonej zgodzie.</p>
    <ul>
      <li><strong>Cel:</strong> kontakt z Tobą e-mailem i telefonem w sprawie ubezpieczeń: umówienie rozmowy, przygotowanie propozycji oraz informowanie o ofercie ubezpieczeń.</li>
      <li><strong>Podstawa:</strong> Twoja zgoda (art. 6 ust. 1 lit. a RODO) oraz działania na Twoje żądanie przed ewentualnym zawarciem umowy (art. 6 ust. 1 lit. b RODO).</li>
      <li><strong>Jak długo:</strong> bezterminowo, czyli do czasu, aż wycofasz zgodę. Wystarczy, że napiszesz do mnie albo zadzwonisz. Jeśli zawrzemy umowę, dane z nią związane przechowuję przez okres wymagany przepisami.</li>
      <li><strong>Kto jeszcze ma dostęp:</strong> formularz jest wysyłany przez serwer firmy hostingowej (VH.pl) na moją skrzynkę e-mail, prowadzoną przez Google. Te firmy przetwarzają dane w moim imieniu.</li>
      <li><strong>Twoje prawa:</strong> możesz w każdej chwili wycofać zgodę (bez wpływu na to, co działo się wcześniej), poprosić o dostęp do danych, ich poprawienie, usunięcie lub ograniczenie przetwarzania, przeniesienie danych oraz złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych.</li>
    </ul>
    <p>Podanie danych jest dobrowolne, ale bez wypełnienia wszystkich pól i zaznaczenia zgody formularza nie da się wysłać.</p>

    '''
    s, n = re.subn(r'<h2 id="formularz">.*?(?=<h2)', wizyta, s, count=1, flags=re.S)
    if not n:
        sys.exit('polityka-prywatnosci.html: nie znalazłem sekcji formularza')
    s = s.replace('Nie wykorzystuję ich do analizy ani marketingu.', 'Korzystam z nich tylko w postaci zbiorczych statystyk odwiedzin (np. liczby wejść w tygodniu), bez profilowania i bez plików cookie.')
    if 'MailerLite' in s or 'Mapa potrzeb' in s:
        sys.exit('landing/polityka-prywatnosci.html: zostały stare treści')
    (OUT / p).write_text(s, encoding='utf-8')

def popraw_analizy():
    for plik in (OUT / 'analiza').glob('*/index.html'):
        s = plik.read_text(encoding='utf-8')
        s = s.replace('Wyślij mi ten PDF e-mailem albo zadzwoń. Ty decydujesz, czy i kiedy go pokażesz.',
                      'Umów wizytę albo zadzwoń. PDF możesz pokazać mi na rozmowie, jeśli zechcesz.')
        s = s.replace('<a class="needs-muted" href="../../index.html">Wróć na stronę główną</a>',
                      '<a class="needs-muted" href="../../index.html#umow-wizyte">Umów wizytę</a>\n<a class="needs-muted" href="../../index.html">Wróć na stronę główną</a>')
        plik.write_text(s, encoding='utf-8')

PYTANIA = [
    ('Czy rozmowa coś kosztuje?', [
        'Nie. Pierwsza rozmowa jest bezpłatna i do niczego Cię nie zobowiązuje. Jej celem jest to, żebym dobrze zrozumiał Twoją sytuację, a Ty żebyś wiedział, jakie masz możliwości.',
        'Jeśli po rozmowie uznasz, że na razie nie potrzebujesz nowej polisy, to też jest dobry wynik. Nikt nie będzie Cię namawiał ani dzwonił w kółko.']),
    ('Jak wygląda pierwsza rozmowa?', [
        'Po wysłaniu formularza oddzwaniam i ustalamy termin, który Ci pasuje. Możemy porozmawiać przez telefon, online albo spotkać się osobiście.',
        'Pytam o to, co chcesz chronić: rodzinę, dom, samochód, firmę albo swoją pracę. Na tej podstawie mówię, jakie ubezpieczenia mają sens, a które możesz sobie odpuścić.']),
    ('Co warto przygotować?', [
        'Jeśli masz już jakąś polisę, weź ją ze sobą albo miej pod ręką. Razem sprawdzimy, co naprawdę obejmuje, jakie ma limity i wyłączenia, i czy coś się w niej nie dubluje.',
        'Jeśli nie masz żadnej polisy, nic nie musisz przygotowywać. Wystarczy, że wiesz, na czym Ci zależy.']),
    ('Czy muszę od razu coś podpisać?', [
        'Nie. Najpierw omawiamy zakres, sumy ubezpieczenia, limity i wyłączenia. Dostajesz propozycję i masz czas, żeby ją spokojnie przeczytać.',
        'Decyzję podejmujesz Ty, wtedy gdy wszystko jest dla Ciebie jasne. Najpierw zrozum, co obejmuje polisa, dopiero potem ją podpisz.']),
    ('Czy pomagasz także firmom?', [
        'Tak. Zajmuję się ubezpieczeniem firmy, jej majątku, pojazdów i odpowiedzialności cywilnej, a także ochroną zarządu i OC zawodowym.',
        'Jeśli prowadzisz działalność, możemy przejrzeć Twoje ryzyka razem: od szkód w biurze czy magazynie po błędy w pracy, za które klient może żądać odszkodowania.']),
    ('Co się dzieje z danymi z formularza?', [
        'Dane z formularza służą tylko do tego, żebym mógł kontaktować się z Tobą e-mailem i telefonem w sprawie ubezpieczeń. Nie sprzedaję ich ani nie przekazuję nikomu do celów reklamowych.',
        'Zgodę możesz wycofać w każdej chwili. Szczegóły, w tym Twoje prawa, znajdziesz w polityce prywatności.']),
]

def zbuduj_pytania():
    s = (OUT / 'polityka-prywatnosci.html').read_text(encoding='utf-8')
    a, b = s.index('  <main id="tresc"'), s.index('  </main>') + len('  </main>')
    tresc = ['  <main id="tresc" tabindex="-1" class="wrap legal-page lp-pytania">',
             '    <h1>FAQ</h1>']
    for pyt, akapity in PYTANIA:
        tresc.append(f'    <h2>{pyt}</h2>')
        tresc += [f'    <p>{t}</p>' for t in akapity]
    tresc.append('    <p><a href="index.html#umow-wizyte">Umów wizytę</a> albo przeczytaj <a href="polityka-prywatnosci.html">politykę prywatności</a>.</p>')
    tresc.append('    <p class="lp-polityka lp-dol"><a href="index.html">Wróć na stronę główną</a></p>')
    tresc.append('  </main>')
    s = s[:a] + '\n'.join(tresc) + s[b:]
    s = re.sub(r'<title>.*?</title>', '<title>FAQ | magikprzezz.pl</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Odpowiedzi na częste pytania przed rozmową o ubezpieczeniu: koszt, przebieg rozmowy, co przygotować i co dzieje się z danymi.">', s, count=1)
    (OUT / 'pytania.html').write_text(s, encoding='utf-8')

O_MNIE = [
    'Pomagam zrozumieć, co obejmuje polisa, jakich kosztów nie pokryje i kiedy ubezpieczyciel może odmówić wypłaty. Chcę, żebyś wiedział, za co płacisz.',
    'Zajmuję się ubezpieczeniami życia i zdrowia, domu i mieszkania, samochodu, podróży, firmy i zarządu oraz OC zawodowym. Dla każdego z tych obszarów zaczynamy od tego samego: od Twojej sytuacji, a nie od gotowego produktu.',
]
O_MNIE_ZASADY = [
    ('Najpierw potrzeby, potem produkt.', 'Zaczynamy od tego, co naprawdę chcesz chronić. Dopiero wtedy szukamy ubezpieczenia, które do tego pasuje.'),
    ('Zakres, limity i wyłączenia.', 'Omawiamy je wprost, zanim cokolwiek podpiszesz. Wiesz, w jakiej sytuacji polisa wypłaci pieniądze, a w jakiej nie.'),
    ('Bez presji.', 'Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje. Decyzję podejmujesz Ty, wtedy gdy wszystko jest dla Ciebie jasne.'),
]

def zbuduj_o_mnie():
    s = (OUT / 'polityka-prywatnosci.html').read_text(encoding='utf-8')
    a, b = s.index('  <main id="tresc"'), s.index('  </main>') + len('  </main>')
    tresc = ['  <main id="tresc" tabindex="-1" class="wrap legal-page lp-o-mnie">',
             '    <h1>O mnie</h1>',
             '    <h2>Marcel Mazik. <span class="chrome">Polisy prostym językiem.</span></h2>']
    tresc += [f'    <p>{t}</p>' for t in O_MNIE]
    tresc.append('    <h2>Jak pracuję</h2>')
    tresc += [f'    <p><strong>{z}</strong> {t}</p>' for z, t in O_MNIE_ZASADY]
    tresc.append('    <p><a href="index.html#umow-wizyte">Umów wizytę</a> albo zajrzyj do <a href="pytania.html">FAQ</a>.</p>')
    tresc.append('    <p class="lp-polityka lp-dol"><a href="index.html">Wróć na stronę główną</a></p>')
    tresc.append('  </main>')
    s = s[:a] + '\n'.join(tresc) + s[b:]
    s = re.sub(r'<title>.*?</title>', '<title>O mnie | magikprzezz.pl</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Marcel Mazik: ubezpieczenia wyjaśnione prostym językiem. Najpierw potrzeby, potem produkt, bez presji.">', s, count=1)
    (OUT / 'o-mnie.html').write_text(s, encoding='utf-8')

if __name__ == '__main__':
    kopiuj()
    zbuduj_index()
    zbuduj_polityke()
    zbuduj_pytania()
    zbuduj_o_mnie()
    popraw_analizy()
    import landing_en
    landing_en.zbuduj_en()
    print('Gotowe: landing/')
