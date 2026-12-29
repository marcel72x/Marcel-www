#!/usr/bin/env python3
"""Angielska wersja landingu (landing/en/), budowana z polskich plików w landing/.

Wywołuje ją narzedzia/landing.py na końcu budowania. Słownik bazowy to T z jezyki.py
(teksty wspólne ze stroną główną), a poniżej są teksty tylko z landingu.
Skrypt zatrzyma się i wypisze polskie zdania, których brakuje w słowniku.
"""
import re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jezyki

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'landing'

STRONY = {  # plik polski -> plik angielski
    'index.html': 'index.html',
    'pytania.html': 'faq.html',
    'polityka-prywatnosci.html': 'privacy.html',
    'dziekuje.html': 'thanks.html',
    'o-mnie.html': 'about.html',
}

EN = {
 # <head>
 'magikprzezz.pl | Umów bezpłatną rozmowę o ubezpieczeniu': 'magikprzezz.pl | Book a free conversation about insurance',
 'Ubezpieczenia z Marcelem Mazikiem. Sprawdź, co warto ubezpieczyć, i umów bezpłatną rozmowę o swojej ochronie.':
   'Insurance with Marcel Mazik. Find out what is worth insuring and book a free conversation about your cover.',
 'Życie, dom, samochód, podróże, firma i OC zawodowe. Umów bezpłatną rozmowę o swojej ochronie.':
   'Life, home, car, travel, business and professional liability. Book a free conversation about your cover.',
 'Polityka prywatności | magikprzezz.pl': 'Privacy policy | magikprzezz.pl',
 'Jak strona magikprzezz.pl traktuje Twoje dane: formularz „Umów wizytę” tylko za Twoją zgodą, bez śledzenia i plików cookie.':
   'How magikprzezz.pl handles your data: the “Book a visit” form only with your consent, no tracking and no cookies.',
 'Odpowiedzi na częste pytania przed rozmową o ubezpieczeniu: koszt, przebieg rozmowy, co przygotować i co dzieje się z danymi.':
   'Answers to common questions before a conversation about insurance: cost, how it works, what to prepare and what happens to your data.',
 'Dziękuję | magikprzezz.pl': 'Thank you | magikprzezz.pl',
 'Dziękuję za wiadomość. Oddzwonię, żeby umówić rozmowę.': 'Thank you for your message. I will call you back to arrange a conversation.',
 # strona główna landingu
 'Pomagam dobrać ubezpieczenie do tego, co naprawdę chcesz chronić. Sprawdź swoje obszary i umów bezpłatną rozmowę.':
   'I help you choose insurance for what you really want to protect. Look through your areas and book a free conversation.',
 '<strong>Bez presji.</strong> Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.':
   '<strong>No pressure.</strong> The first conversation is free and without obligation.',
 'Wypełnij formularz. Oddzwonię i ustalimy termin, który Ci pasuje. Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje.':
   'Fill in the form. I will call you back and we will find a time that suits you. The first conversation is free and without obligation.',
 '<li>Wysyłasz formularz.</li><li>Oddzwaniam i ustalamy termin.</li><li>Rozmawiamy o tym, co chcesz chronić.</li>':
   '<li>You send the form.</li><li>I call you back and we set a date.</li><li>We talk about what you want to protect.</li>',
 'Porozmawiajmy o Twojej <span class="chrome">ochronie.</span>': 'Let’s talk about <span class="chrome">your cover.</span>',
 'Najpierw zrozum, co obejmuje polisa. Dopiero potem ją podpisz.': 'First understand what the policy covers. Only then sign it.',
 '<h3 id="formularz">Umów wizytę</h3>': '<h3 id="formularz">Book a visit</h3>',
 '>Imię</label>': '>First name</label>',
 '>Numer telefonu</label>': '>Phone number</label>',
 'Zgadzam się na przetwarzanie moich <a href="polityka-prywatnosci.html#wizyta">danych osobowych</a>.':
   'I agree to the processing of my <a href="privacy.html#wizyta">personal data</a>.',
 '>Umów wizytę</button>': '>Book a visit</button>',
 'data-ok="Dziękuję! Oddzwonię, żeby ustalić termin."': 'data-ok="Thank you! I will call you back to set a date."',
 '>Wróć na górę</a>': '>Back to top</a>',
 '>↑ Wróć na górę</a>': '>↑ Back to top</a>',
 '>← Wróć na stronę główną</a>': '>← Back to the home page</a>',
 '>Wróć na stronę główną</a>': '>Back to the home page</a>',
 # FAQ
 'Czy rozmowa coś kosztuje?': 'Does the conversation cost anything?',
 'Nie. Pierwsza rozmowa jest bezpłatna i do niczego Cię nie zobowiązuje. Jej celem jest to, żebym dobrze zrozumiał Twoją sytuację, a Ty żebyś wiedział, jakie masz możliwości.':
   'No. The first conversation is free and puts you under no obligation. Its purpose is for me to understand your situation well, and for you to know what your options are.',
 'Jeśli po rozmowie uznasz, że na razie nie potrzebujesz nowej polisy, to też jest dobry wynik. Nikt nie będzie Cię namawiał ani dzwonił w kółko.':
   'If after the conversation you decide you don’t need a new policy for now, that is a good outcome too. Nobody will push you or keep calling.',
 'Jak wygląda pierwsza rozmowa?': 'What does the first conversation look like?',
 'Po wysłaniu formularza oddzwaniam i ustalamy termin, który Ci pasuje. Możemy porozmawiać przez telefon, online albo spotkać się osobiście.':
   'After you send the form, I call you back and we set a time that suits you. We can talk by phone, online or meet in person.',
 'Pytam o to, co chcesz chronić: rodzinę, dom, samochód, firmę albo swoją pracę. Na tej podstawie mówię, jakie ubezpieczenia mają sens, a które możesz sobie odpuścić.':
   'I ask what you want to protect: your family, home, car, business or your work. Based on that, I tell you which insurance makes sense and which you can skip.',
 'Co warto przygotować?': 'What should I prepare?',
 'Jeśli masz już jakąś polisę, weź ją ze sobą albo miej pod ręką. Razem sprawdzimy, co naprawdę obejmuje, jakie ma limity i wyłączenia, i czy coś się w niej nie dubluje.':
   'If you already have a policy, bring it along or keep it at hand. Together we will check what it really covers, what limits and exclusions it has, and whether anything is duplicated.',
 'Jeśli nie masz żadnej polisy, nic nie musisz przygotowywać. Wystarczy, że wiesz, na czym Ci zależy.':
   'If you don’t have any policy, you don’t need to prepare anything. It is enough to know what matters to you.',
 'Czy muszę od razu coś podpisać?': 'Do I have to sign anything straight away?',
 'Nie. Najpierw omawiamy zakres, sumy ubezpieczenia, limity i wyłączenia. Dostajesz propozycję i masz czas, żeby ją spokojnie przeczytać.':
   'No. First we go through the scope, sums insured, limits and exclusions. You get a proposal and have time to read it calmly.',
 'Decyzję podejmujesz Ty, wtedy gdy wszystko jest dla Ciebie jasne. Najpierw zrozum, co obejmuje polisa, dopiero potem ją podpisz.':
   'You make the decision, when everything is clear to you. First understand what the policy covers, only then sign it.',
 'Czy pomagasz także firmom?': 'Do you also help businesses?',
 'Tak. Zajmuję się ubezpieczeniem firmy, jej majątku, pojazdów i odpowiedzialności cywilnej, a także ochroną zarządu i OC zawodowym.':
   'Yes. I deal with insurance for businesses, their property, vehicles and third-party liability, as well as cover for management and professional liability.',
 'Jeśli prowadzisz działalność, możemy przejrzeć Twoje ryzyka razem: od szkód w biurze czy magazynie po błędy w pracy, za które klient może żądać odszkodowania.':
   'If you run a business, we can go through your risks together: from damage in the office or warehouse to mistakes at work for which a client may claim compensation.',
 'Co się dzieje z danymi z formularza?': 'What happens to the data from the form?',
 'Imię, e-mail i numer telefonu z formularza służą tylko do tego, żebym mógł się z Tobą skontaktować i umówić rozmowę. Nie sprzedaję ich ani nie przekazuję nikomu do celów reklamowych.':
   'The name, email and phone number from the form are used only so that I can contact you and arrange a conversation. I don’t sell them or pass them on to anyone for advertising.',
 'Zgodę możesz wycofać w każdej chwili. Szczegóły, w tym Twoje prawa, znajdziesz w polityce prywatności.':
   'You can withdraw your consent at any time. Details, including your rights, are in the privacy policy.',
 '<a href="index.html#umow-wizyte">Umów wizytę</a> albo przeczytaj <a href="polityka-prywatnosci.html">politykę prywatności</a>.':
   '<a href="index.html#umow-wizyte">Book a visit</a> or read the <a href="privacy.html">privacy policy</a>.',
 # polityka prywatności
 'Krótko: strona zbiera Twoje dane tylko wtedy, gdy wyślesz formularz „Umów wizytę” i zaznaczysz zgodę. Nie ma kont ani narzędzi śledzących.':
   'In short: the website collects your data only when you send the “Book a visit” form and tick the consent box. There are no accounts and no tracking tools.',
 '<h2 id="wizyta">Formularz „Umów wizytę”</h2>': '<h2 id="wizyta">The “Book a visit” form</h2>',
 'Jeśli wyślesz formularz, przetwarzam Twoje imię, adres e-mail, numer telefonu oraz informację o udzielonej zgodzie.':
   'If you send the form, I process your first name, email address, phone number and a record of your consent.',
 '<strong>Cel:</strong> kontakt z Tobą i umówienie rozmowy o ubezpieczeniu.':
   '<strong>Purpose:</strong> contacting you and arranging a conversation about insurance.',
 '<strong>Podstawa:</strong> Twoja zgoda (art. 6 ust. 1 lit. a RODO) oraz działania na Twoje żądanie przed ewentualnym zawarciem umowy (art. 6 ust. 1 lit. b RODO).':
   '<strong>Legal basis:</strong> your consent (Art. 6(1)(a) GDPR) and steps taken at your request before a possible contract (Art. 6(1)(b) GDPR).',
 '<strong>Jak długo:</strong> do czasu zakończenia sprawy, nie dłużej niż 12 miesięcy od wysłania formularza, chyba że zawrzemy umowę. Wtedy dane przechowuję przez okres wymagany przepisami.':
   '<strong>How long:</strong> until the matter is closed, no longer than 12 months after you send the form, unless we sign a contract. Then I keep the data for as long as the law requires.',
 '<strong>Kto jeszcze ma dostęp:</strong> formularz jest wysyłany przez serwer firmy hostingowej (VH.pl) na moją skrzynkę e-mail, prowadzoną przez Google. Te firmy przetwarzają dane w moim imieniu.':
   '<strong>Who else has access:</strong> the form is sent through the server of my hosting company (VH.pl) to my email inbox, run by Google. These companies process the data on my behalf.',
 'Podanie danych jest dobrowolne, ale bez imienia, adresu e-mail, numeru telefonu i zgody nie mogę się z Tobą skontaktować.':
   'Providing your data is voluntary, but without your first name, email address, phone number and consent I cannot contact you.',
 'Serwer, na którym działa strona, może automatycznie zapisywać techniczne informacje o połączeniu (np. adres IP i czas wizyty) w celu zapewnienia bezpieczeństwa i działania usługi. Korzystam z nich tylko w postaci zbiorczych statystyk odwiedzin (np. liczby wejść w tygodniu), bez profilowania i bez plików cookie.':
   'The server that runs the website may automatically log technical details of the connection (e.g. IP address and time of visit) to keep the service secure and working. I use them only as aggregated visit statistics (e.g. the number of visits per week), without profiling and without cookies.',
 '<strong>Twoje prawa:</strong> możesz w każdej chwili wycofać zgodę (bez wpływu na to, co działo się wcześniej), poprosić o dostęp do danych, ich poprawienie, usunięcie lub ograniczenie przetwarzania, przeniesienie danych oraz złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych.':
   '<strong>Your rights:</strong> you can withdraw your consent at any time (this does not affect anything done before), ask for access to your data, its correction, deletion or restriction of processing, data portability, and lodge a complaint with the Polish data protection authority (UODO).',
 'aria-label="W liczbach"': 'aria-label="In numbers"',
 # zakres kafelków
 'Pieniądze dla bliskich, gdy Ciebie zabraknie, na spłatę kredytu i codzienne wydatki.': 'Money for your loved ones if you are gone, to pay off loans and cover everyday costs.',
 'Poważne zachorowanie, pobyt w szpitalu i operacje.': 'Serious illness, hospital stays and surgery.',
 'Trwały uszczerbek po wypadku i niezdolność do pracy.': 'Permanent injury after an accident and inability to work.',
 'Prywatna opieka medyczna dla Ciebie i rodziny.': 'Private medical care for you and your family.',
 'Mury, dach, okna i stałe elementy, np. po pożarze, zalaniu albo wichurze.': 'Walls, roof, windows and fixtures, e.g. after a fire, flood or storm.',
 'Wyposażenie i sprzęt, także od kradzieży z włamaniem.': 'Contents and equipment, including burglary.',
 'OC w życiu prywatnym, gdy np. zalejesz sąsiada.': 'Personal liability, e.g. when you flood your neighbour.',
 'Pomoc w nagłej sytuacji: hydraulik, elektryk, ślusarz.': 'Emergency help: plumber, electrician, locksmith.',
 'Obowiązkowe OC, czyli szkody wyrządzone innym.': 'Compulsory third-party liability for damage you cause to others.',
 'Autocasco: Twoje auto po stłuczce, kradzieży albo zniszczeniu.': 'Comprehensive cover: your own car after a collision, theft or damage.',
 'Assistance: holowanie, auto zastępcze, pomoc na drodze.': 'Assistance: towing, replacement car, roadside help.',
 'NNW kierowcy i pasażerów oraz ochrona szyb.': 'Personal accident cover for driver and passengers, and glass cover.',
 'Koszty leczenia i transportu medycznego za granicą.': 'Medical treatment and medical transport abroad.',
 'Bagaż: zgubiony, skradziony albo opóźniony.': 'Luggage: lost, stolen or delayed.',
 'Rezygnacja z wyjazdu i odwołany lot.': 'Trip cancellation and cancelled flights.',
 'Sporty, także zimowe, i OC w podróży.': 'Sports, including winter sports, and liability while travelling.',
 'Majątek firmy: budynki, maszyny, towar i sprzęt.': 'Business property: buildings, machinery, stock and equipment.',
 'OC działalności za szkody wyrządzone klientom i innym.': 'Business liability for damage caused to clients and others.',
 'Flota pojazdów firmowych.': 'Company vehicle fleet.',
 'D&amp;O, czyli ochrona prywatnego majątku członków zarządu.': 'D&amp;O: protecting the personal assets of board members.',
 'Błąd w pracy, przez który klient lub pacjent traci pieniądze.': 'A mistake at work that costs a client or patient money.',
 'Koszty obrony i roszczeń, także po latach.': 'Defence costs and claims, even years later.',
 'Ubezpieczenia obowiązkowe dla wielu zawodów i dobrowolne rozszerzenia.': 'Compulsory cover for many professions and voluntary extensions.',
 'Zakres dopasowany do tego, czym naprawdę się zajmujesz.': 'Cover matched to what you really do.',
 # O mnie
 'O mnie | magikprzezz.pl': 'About me | magikprzezz.pl',
 'Marcel Mazik: ubezpieczenia wyjaśnione prostym językiem. Najpierw potrzeby, potem produkt, bez presji.': 'Marcel Mazik: insurance explained in plain language. Needs first, product second, no pressure.',
 '<h1>O mnie</h1>': '<h1>About me</h1>',
 'Marcel Mazik. <span class="chrome">Polisy prostym językiem.</span>': 'Marcel Mazik. <span class="chrome">Policies in plain language.</span>',
 'Pomagam zrozumieć, co obejmuje polisa, jakich kosztów nie pokryje i kiedy ubezpieczyciel może odmówić wypłaty. Chcę, żebyś wiedział, za co płacisz.': 'I help you understand what a policy covers, which costs it will not pay and when the insurer may refuse to pay out. I want you to know what you are paying for.',
 'Zajmuję się ubezpieczeniami życia i zdrowia, domu i mieszkania, samochodu, podróży, firmy i zarządu oraz OC zawodowym. Dla każdego z tych obszarów zaczynamy od tego samego: od Twojej sytuacji, a nie od gotowego produktu.': 'I work with life and health, home, car, travel, business and management insurance, and professional liability. In each of these areas we start the same way: with your situation, not with a ready-made product.',
 '<h2>Jak pracuję</h2>': '<h2>How I work</h2>',
 '<strong>Najpierw potrzeby, potem produkt.</strong> Zaczynamy od tego, co naprawdę chcesz chronić. Dopiero wtedy szukamy ubezpieczenia, które do tego pasuje.': '<strong>Needs first, product second.</strong> We start with what you really want to protect. Only then do we look for insurance that fits.',
 '<strong>Zakres, limity i wyłączenia.</strong> Omawiamy je wprost, zanim cokolwiek podpiszesz. Wiesz, w jakiej sytuacji polisa wypłaci pieniądze, a w jakiej nie.': '<strong>Scope, limits and exclusions.</strong> We talk about them openly before you sign anything. You know when the policy will pay out and when it will not.',
 '<strong>Bez presji.</strong> Pierwsza rozmowa jest bezpłatna i do niczego nie zobowiązuje. Decyzję podejmujesz Ty, wtedy gdy wszystko jest dla Ciebie jasne.': '<strong>No pressure.</strong> The first conversation is free and without obligation. You make the decision, when everything is clear to you.',
 '<a href="index.html#umow-wizyte">Umów wizytę</a> albo zajrzyj do <a href="pytania.html">FAQ</a>.': '<a href="index.html#umow-wizyte">Book a visit</a> or have a look at the <a href="faq.html">FAQ</a>.',
 '>O mnie</a>': '>About me</a>',
 # podziękowanie
 '<p class="label">Formularz wysłany</p>': '<p class="label">Form sent</p>',
 '<h1>Dziękuję!</h1>': '<h1>Thank you!</h1>',
 'Mam Twoje zgłoszenie. Oddzwonię, żeby ustalić termin rozmowy. Jeśli wolisz nie czekać, zadzwoń do mnie.':
   'I have received your request. I will call you back to set a date for our conversation. If you prefer not to wait, give me a call.',
 '<span class="contact-kind">Zadzwoń</span>': '<span class="contact-kind">Call</span>',
}

NOTA_POLITYKA = '<p class="lang-note">This is a translation. If the versions differ, the Polish version prevails.</p>'


def przelacznik(pl_plik, jezyk, w_en):
    """PL | EN jako zwykłe podkreślone linki w górnym pasku."""
    pl = ('../' if w_en else '') + pl_plik
    en = ('' if w_en else 'en/') + STRONY[pl_plik]
    a_pl = f'<a href="{pl}" lang="pl" hreflang="pl"' + (' aria-current="true"' if jezyk == 'pl' else '') + '>PL</a>'
    a_en = f'<a href="{en}" lang="en" hreflang="en"' + (' aria-current="true"' if jezyk == 'en' else '') + '>EN</a>'
    etykieta = 'Język strony' if jezyk == 'pl' else 'Language'
    return f'<nav class="lp-jezyk" aria-label="{etykieta}">{a_pl}<span aria-hidden="true">|</span>{a_en}</nav>'


def wstaw_przelacznik(s, pl_plik, jezyk):
    s, n = re.subn(r'(<button type="button" class="theme-toggle".*?</button>)',
                   lambda m: m.group(1) + '\n        ' + przelacznik(pl_plik, jezyk, jezyk == 'en'), s, count=1, flags=re.S)
    if not n:
        sys.exit(f'landing/{pl_plik}: nie znalazłem przełącznika motywu')
    return s


def tlumacz(s, pl_plik):
    slownik = {pl: en for pl, (en, _de) in jezyki.T.items()}
    slownik.update(EN)
    for pl in sorted(slownik, key=len, reverse=True):
        s = s.replace(pl, slownik[pl])
    s = s.replace('<html lang="pl">', '<html lang="en">').replace('content="pl_PL"', 'content="en_GB"')
    s = re.sub(r'(href|src|action|data-adres)="(assets/|analiza/|kontakt\.php)', r'\1="../\2', s)
    for pl, en in STRONY.items():
        s = re.sub(rf'href="{re.escape(pl)}(#[^"]*)?"', lambda m: f'href="{en}{m.group(1) or ""}"', s)
    s = s.replace('data-dziekuje="dziekuje.html"', 'data-dziekuje="thanks.html"')
    if pl_plik == 'polityka-prywatnosci.html':
        s = re.sub(r'(<p class="intro">.*?</p>)', lambda m: m.group(1) + '\n    ' + NOTA_POLITYKA, s, count=1, flags=re.S)
    return s


def zbuduj_en():
    (OUT / 'en').mkdir(exist_ok=True)
    braki = 0
    for pl_plik, en_plik in STRONY.items():
        s = (OUT / pl_plik).read_text(encoding='utf-8')
        en = tlumacz(wstaw_przelacznik(s, pl_plik, 'en'), pl_plik)
        zle = [b for b in jezyki.leftovers(en) if jezyki.POLISH.search(re.sub(r'magikprzezz|Marcel Mazik', '', b))]
        if zle:
            braki += len(zle)
            print(f'\n[en] {pl_plik}: brak tłumaczenia dla:')
            for b in zle:
                print('  ', b)
        (OUT / 'en' / en_plik).write_text(en, encoding='utf-8')
        (OUT / pl_plik).write_text(wstaw_przelacznik(s, pl_plik, 'pl'), encoding='utf-8')
    if braki:
        sys.exit(f'\nUzupełnij słownik EN w narzedzia/landing_en.py ({braki} miejsc).')
