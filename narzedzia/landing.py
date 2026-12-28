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
          <p class="label">Umów wizytę</p>
          <h2 id="contact-title">Porozmawiajmy o Twojej <span class="chrome">ochronie.</span></h2>
          <p>Zostaw imię i numer telefonu. Oddzwonię i ustalimy termin, który Ci pasuje. Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.</p>
          <ol class="lp-wizyta-kroki"><li>Wysyłasz formularz.</li><li>Oddzwaniam i ustalamy termin.</li><li>Rozmawiamy o tym, co chcesz chronić.</li></ol>
          <p class="lp-wizyta-lub">Wolisz od razu?</p>
          <div class="contact-actions">
            <a class="btn secondary contact-link" data-dane="telefon" href="#umow-wizyte" hidden><span class="contact-kind">Zadzwoń</span><span data-wartosc></span></a>
            <a class="btn secondary contact-link" data-dane="email" href="#umow-wizyte" hidden><span class="contact-kind">Napisz</span><span data-wartosc></span></a>
          </div>
        </div>
        <form class="lead-form" id="lead-form" novalidate aria-labelledby="formularz" action="kontakt.php" method="post" data-tryb="adres" data-adres="kontakt.php" data-dziekuje="dziekuje.html" data-ok="Dziękuję! Oddzwonię, żeby ustalić termin.">
          <h3 id="formularz">Umów wizytę</h3>
          <p class="lead-uwaga">Pola z gwiazdką są wymagane.</p>
          <label for="lead-imie">Imię *</label>
          <input class="lead-pole" id="lead-imie" name="imie" type="text" autocomplete="given-name" required maxlength="60">
          <label for="lead-telefon">Numer telefonu *</label>
          <input class="lead-pole" id="lead-telefon" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required maxlength="20" placeholder="np. 600 100 200">
          <label for="lead-email">E-mail (opcjonalnie)</label>
          <input class="lead-pole" id="lead-email" name="email" type="email" autocomplete="email" maxlength="120" placeholder="np. jan@poczta.pl">
          <label for="lead-temat">Czego dotyczy rozmowa?</label>
          <select class="lead-pole" id="lead-temat" name="temat">
            <option value="">Wybierz (opcjonalnie)</option><option>Życie i zdrowie</option><option>Dom i mieszkanie</option><option>Samochód</option><option>Podróże</option><option>Firma</option><option>OC zawodowe</option><option>Coś innego</option>
          </select>
          <label for="lead-pora">Kiedy najlepiej zadzwonić?</label>
          <select class="lead-pole" id="lead-pora" name="pora">
            <option value="">Obojętnie</option><option>Rano</option><option>W ciągu dnia</option><option>Po 17:00</option>
          </select>
          <label for="lead-wiadomosc">Wiadomość (opcjonalnie)</label>
          <textarea class="lead-pole" id="lead-wiadomosc" name="wiadomosc" rows="3" maxlength="1000" placeholder="Nie wpisuj tu informacji o zdrowiu."></textarea>
          <div class="lead-miodek" aria-hidden="true"><label for="lead-www">Strona www</label><input id="lead-www" name="www" type="text" tabindex="-1" autocomplete="off"></div>
          <label class="lead-zgoda"><input type="checkbox" name="zgoda" id="lead-zgoda" required> Zgadzam się na przetwarzanie moich danych podanych w formularzu w celu kontaktu i umówienia wizyty w sprawie ubezpieczeń. Zgodę mogę wycofać w każdej chwili. *</label>
          <p class="lead-rodo">Administratorem danych jest Marcel Mazik. Szczegóły i Twoje prawa: <a href="polityka-prywatnosci.html#wizyta">polityka prywatności</a>.</p>
          <button class="btn primary lead-wyslij" type="submit">Umów wizytę</button>
          <p class="lead-status" id="lead-status" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>'''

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
         '<a href="#ochrona">Obszary ochrony</a><a href="#jak-to-dziala">Jak to działa</a><a href="#o-mnie">O mnie</a><a href="#faq">Pytania</a><a href="#umow-wizyte">Umów wizytę</a></nav>\n      <div class="top-tools">'),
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
    # Bez rozwijanego menu (Marcel 2026-12-28); w prawym górnym rogu zostaje tylko przełącznik motywu.
    s, n = re.subn(r'\s*<details class="mobile-nav">.*?</details>', '', s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem rozwijanego menu')
    # Polityka prywatności jako zwykły podkreślony link na dole, nad wierszem z rokiem.
    s = podmien(s, '    <small>© <span data-rok>', '    <p class="lp-polityka"><a href="polityka-prywatnosci.html">Polityka prywatności</a></p>\n    <small>© <span data-rok>', p)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\s*', '', s)
    # Pytania i odpowiedzi pod landing.
    s = re.sub(r'(<div class="v28-questions reveal">).*?(</div>\s*</section>)', r'''\1
        <details><summary>Czy rozmowa coś kosztuje?</summary><p>Nie. Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.</p></details>
        <details><summary>Co warto przygotować?</summary><p>Obecną polisę, jeśli ją masz. Pomoże też PDF z pytań przy wybranym obszarze, ale nie jest konieczny.</p></details>
        <details><summary>Czy pomagasz także firmom?</summary><p>Tak. Zajmuję się ubezpieczeniem firmy, jej majątku, pojazdów i odpowiedzialności, a także OC zawodowym.</p></details>
        <details><summary>Co się dzieje z danymi z formularza?</summary><p>Służą tylko do tego, żebym mógł oddzwonić i umówić rozmowę. Szczegóły są w polityce prywatności.</p></details>
      \2''', s, count=1, flags=re.S)
    # Sekcja kontaktu na końcu staje się „Umów wizytę” z formularzem.
    s, n = re.subn(r'    <section class="wrap contact" id="kontakt".*?</section>', FORMULARZ, s, count=1, flags=re.S)
    if not n:
        sys.exit('index.html: nie znalazłem sekcji kontakt')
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
    s = re.sub(r'<meta name="description"[^>]*>', '<meta name="description" content="Jak strona magikprzezz.pl traktuje Twoje dane: formularz „Umów wizytę” tylko za Twoją zgodą, bez śledzenia i plików cookie.">', s, count=1)
    s = s.replace('<title>Polityka prywatności | Magik przez Z</title>', '<title>Polityka prywatności | magikprzezz.pl</title>')
    s = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">Krótko: strona zbiera Twoje dane tylko wtedy, gdy wyślesz formularz „Umów wizytę” i zaznaczysz zgodę. Nie ma kont ani narzędzi śledzących. Odpowiedzi z pytań przy obszarach ochrony zostają na Twoim urządzeniu.</p>', s, count=1, flags=re.S)
    s = re.sub(r'<h2>Mapa potrzeb</h2>\s*<p>.*?</p>', '<h2>Pytania przy obszarach ochrony</h2>\n    <p>Odpowiedzi zaznaczone w pytaniach o życie, dom, samochód, podróże, firmę i OC zawodowe zostają wyłącznie w Twojej przeglądarce. Nie są wysyłane na serwer ani zapisywane. Plik PDF powstaje na Twoim urządzeniu i to Ty decydujesz, czy komuś go pokażesz.</p>', s, count=1, flags=re.S)
    wizyta = '''<h2 id="wizyta">Formularz „Umów wizytę”</h2>
    <p>Jeśli wyślesz formularz, przetwarzam Twoje imię, numer telefonu, a jeśli je podasz, także adres e-mail, temat i porę rozmowy, treść wiadomości oraz informację o udzielonej zgodzie.</p>
    <ul>
      <li><strong>Cel:</strong> kontakt z Tobą i umówienie rozmowy o ubezpieczeniu.</li>
      <li><strong>Podstawa:</strong> Twoja zgoda (art. 6 ust. 1 lit. a RODO) oraz działania na Twoje żądanie przed ewentualnym zawarciem umowy (art. 6 ust. 1 lit. b RODO).</li>
      <li><strong>Jak długo:</strong> do czasu zakończenia sprawy, nie dłużej niż 12 miesięcy od wysłania formularza, chyba że zawrzemy umowę. Wtedy dane przechowuję przez okres wymagany przepisami.</li>
      <li><strong>Kto jeszcze ma dostęp:</strong> formularz jest wysyłany przez serwer firmy hostingowej (VH.pl) na moją skrzynkę e-mail, prowadzoną przez Google. Te firmy przetwarzają dane w moim imieniu.</li>
      <li><strong>Twoje prawa:</strong> możesz w każdej chwili wycofać zgodę (bez wpływu na to, co działo się wcześniej), poprosić o dostęp do danych, ich poprawienie, usunięcie lub ograniczenie przetwarzania, przeniesienie danych oraz złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych.</li>
    </ul>
    <p>Podanie danych jest dobrowolne, ale bez imienia, numeru telefonu i zgody nie mogę oddzwonić.</p>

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

if __name__ == '__main__':
    kopiuj()
    zbuduj_index()
    zbuduj_polityke()
    popraw_analizy()
    print('Gotowe: landing/')
