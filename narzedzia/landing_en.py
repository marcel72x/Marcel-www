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
 '>Imię</label>': '>First name</label>',
 '<legend>Gdzie się poznaliśmy?</legend>': '<legend>Where did we meet?</legend>',
 '<span>Na mieście</span>': '<span>In town</span>',
 '>Jakie ubezpieczenie chcesz kupić?</label>': '>What insurance do you want to buy?</label>',
 '>Numer telefonu</label>': '>Phone number</label>',
 'Zgadzam się na kontakt e-mailem i telefonem w sprawie ubezpieczeń oraz na przetwarzanie moich <a href="polityka-prywatnosci.html#wizyta">danych osobowych</a>.':
   'I agree to be contacted by email and phone about insurance and to the processing of my <a href="privacy.html#wizyta">personal data</a>.',
 '>Umów wizytę</button>': '>Book a visit</button>',
 '>Umów wizytę</a></p>': '>Book a visit</a></p>',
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
 'Dane z formularza służą tylko do tego, żebym mógł kontaktować się z Tobą e-mailem i telefonem w sprawie ubezpieczeń. Nie sprzedaję ich ani nie przekazuję nikomu do celów reklamowych.':
   'The data from the form is used only so that I can contact you by email and phone about insurance. I don’t sell it or pass it on to anyone for advertising.',
 'Zgodę możesz wycofać w każdej chwili. Szczegóły, w tym Twoje prawa, znajdziesz w polityce prywatności.':
   'You can withdraw your consent at any time. Details, including your rights, are in the privacy policy.',
 '<a href="index.html#umow-wizyte">Umów wizytę</a> albo przeczytaj <a href="polityka-prywatnosci.html">politykę prywatności</a>.':
   '<a href="index.html#umow-wizyte">Book a visit</a> or read the <a href="privacy.html">privacy policy</a>.',
 # polityka prywatności
 'Krótko: strona zbiera Twoje dane tylko wtedy, gdy wyślesz formularz „Umów wizytę” i zaznaczysz zgodę. Nie ma kont ani narzędzi śledzących.':
   'In short: the website collects your data only when you send the “Book a visit” form and tick the consent box. There are no accounts and no tracking tools.',
 '<h2 id="wizyta">Formularz „Umów wizytę”</h2>': '<h2 id="wizyta">The “Book a visit” form</h2>',
 'Jeśli wyślesz formularz, przetwarzam Twoje imię, informację, gdzie się poznaliśmy, i jakie ubezpieczenie Cię interesuje, numer telefonu, adres e-mail oraz informację o udzielonej zgodzie.':
   'If you send the form, I process your first name, where we met and what insurance you are interested in, your phone number, your email address and a record of your consent.',
 '<strong>Cel:</strong> kontakt z Tobą e-mailem i telefonem w sprawie ubezpieczeń: umówienie rozmowy, przygotowanie propozycji oraz informowanie o ofercie ubezpieczeń.':
   '<strong>Purpose:</strong> contacting you by email and phone about insurance: arranging a conversation, preparing a proposal and informing you about insurance offers.',
 '<strong>Podstawa:</strong> Twoja zgoda (art. 6 ust. 1 lit. a RODO) oraz działania na Twoje żądanie przed ewentualnym zawarciem umowy (art. 6 ust. 1 lit. b RODO).':
   '<strong>Legal basis:</strong> your consent (Art. 6(1)(a) GDPR) and steps taken at your request before a possible contract (Art. 6(1)(b) GDPR).',
 '<strong>Jak długo:</strong> bezterminowo, czyli do czasu, aż wycofasz zgodę. Wystarczy, że napiszesz do mnie albo zadzwonisz. Jeśli zawrzemy umowę, dane z nią związane przechowuję przez okres wymagany przepisami.':
   '<strong>How long:</strong> with no end date, that is until you withdraw your consent. Just write to me or call me. If we sign a contract, I keep the data related to it for as long as the law requires.',
 '<strong>Kto jeszcze ma dostęp:</strong> formularz jest wysyłany przez serwer firmy hostingowej (VH.pl) na moją skrzynkę e-mail, prowadzoną przez Google. Te firmy przetwarzają dane w moim imieniu.':
   '<strong>Who else has access:</strong> the form is sent through the server of my hosting company (VH.pl) to my email inbox, run by Google. These companies process the data on my behalf.',
 'Podanie danych jest dobrowolne, ale bez wypełnienia wszystkich pól i zaznaczenia zgody formularza nie da się wysłać.':
   'Providing your data is voluntary, but the form cannot be sent unless all fields are filled in and the consent box is ticked.',
 'Serwer, na którym działa strona, może automatycznie zapisywać techniczne informacje o połączeniu (np. adres IP i czas wizyty) w celu zapewnienia bezpieczeństwa i działania usługi. Korzystam z nich tylko w postaci zbiorczych statystyk odwiedzin (np. liczby wejść w tygodniu), bez profilowania i bez plików cookie.':
   'The server that runs the website may automatically log technical details of the connection (e.g. IP address and time of visit) to keep the service secure and working. I use them only as aggregated visit statistics (e.g. the number of visits per week), without profiling and without cookies.',
 '<strong>Twoje prawa:</strong> możesz w każdej chwili wycofać zgodę (bez wpływu na to, co działo się wcześniej), poprosić o dostęp do danych, ich poprawienie, usunięcie lub ograniczenie przetwarzania, przeniesienie danych oraz złożyć skargę do Prezesa Urzędu Ochrony Danych Osobowych.':
   '<strong>Your rights:</strong> you can withdraw your consent at any time (this does not affect anything done before), ask for access to your data, its correction, deletion or restriction of processing, data portability, and lodge a complaint with the Polish data protection authority (UODO).',
 'aria-label="W liczbach"': 'aria-label="In numbers"',
 '<p>osoba do wszystkich Twoich ubezpieczeń.</p>': '<p>person for all your insurance.</p>',
 # zakres kafelków
 'Zabezpieczenie kredytu hipotecznego.': 'Protecting your mortgage.',
 'Pieniądze dla dzieci i rodziny, gdy Ciebie zabraknie.': 'Money for your children and family if you are gone.',
 'Ochrona dla osób aktywnych sportowo.': 'Cover for people who play sports.',
 'Poważne zachorowanie: nowotwór, udar, zawał.': 'Serious illness: cancer, stroke, heart attack.',
 'Inwalidztwo i trwała niezdolność do pracy.': 'Disability and permanent inability to work.',
 'Pobyt w szpitalu.': 'Hospital stays.',
 'Świadczenia rodzinne, np. po śmierci rodzica, małżonka lub dziecka.': 'Family benefits, e.g. after the death of a parent, spouse or child.',
 'Odkładanie pieniędzy na emeryturę i marzenia.': 'Saving for retirement and your plans.',
 'Zwrot części składek po zakończeniu polisy.': 'Getting part of your premiums back when the policy ends.',
 'Mury, dach, okna i stałe elementy.': 'Walls, roof, windows and fixtures.',
 'Wyposażenie: meble, sprzęt, ubrania.': 'Contents: furniture, equipment, clothes.',
 'Kradzież z włamaniem i dewastacja.': 'Burglary and vandalism.',
 'Powódź i zalanie.': 'Flood and water damage.',
 'Mieszkanie lub dom na wynajem.': 'A flat or house you rent out.',
 'Zabudowa szeregowa i bliźniak.': 'Terraced and semi-detached houses.',
 'Nieruchomość z kredytem hipotecznym.': 'A property with a mortgage.',
 'Dom, który często stoi pusty.': 'A home that is often empty.',
 'OC w życiu prywatnym: zalanie sąsiada, szkoda zrobiona przez dziecko lub psa.': 'Personal liability: flooding a neighbour, damage done by a child or a dog.',
 'Assistance: hydraulik, elektryk, ślusarz, a także lekarz.': 'Assistance: plumber, electrician, locksmith and a doctor.',
 'Obowiązkowe OC za szkody wyrządzone innym.': 'Compulsory third-party liability.',
 'Autocasco: grad, spadające drzewo, stłuczka z Twojej winy.': 'Comprehensive cover: hail, a falling tree, an accident you caused.',
 'Kradzież auta.': 'Car theft.',
 'Auto parkowane na ulicy.': 'A car parked on the street.',
 'Częste i dalekie trasy.': 'Frequent and long journeys.',
 'Assistance: awaria, holowanie, brak paliwa.': 'Assistance: breakdown, towing, running out of fuel.',
 'NNW kierowcy i pasażerów.': 'Personal accident cover for driver and passengers.',
 'Dodatki: szyby, opony, kluczyki, auto zastępcze, GAP, zielona karta.': 'Extras: glass, tyres, keys, replacement car, GAP, green card.',
 'Koszty leczenia za granicą.': 'Medical costs abroad.',
 'Pomoc medyczna i transport po wypadku.': 'Medical help and transport after an accident.',
 'Uszczerbek na zdrowiu w podróży.': 'Injury while travelling.',
 'Choroby przewlekłe, ciąża i seniorzy.': 'Chronic illness, pregnancy and seniors.',
 'Sporty, także niebezpieczne: narty, nurkowanie.': 'Sports, including risky ones: skiing, diving.',
 'OC w podróży, gdy uszkodzisz czyjeś mienie lub zdrowie.': 'Liability while travelling if you damage someone’s property or health.',
 'Rezygnacja z wyjazdu i zwrot kosztów.': 'Trip cancellation and refund of costs.',
 'OC działalności za szkody wyrządzone innym.': 'Business liability for damage caused to others.',
 'Budynki firmowe i maszyny.': 'Business buildings and machinery.',
 'Wyposażenie: komputery, meble, sprzęt.': 'Equipment: computers, furniture, tools.',
 'Pojazdy firmowe.': 'Company vehicles.',
 'Atak hakerski na systemy firmy.': 'A cyber attack on company systems.',
 'D&amp;O, czyli ochrona członków zarządu.': 'D&amp;O: cover for board members.',
 'Błąd lub zaniedbanie w pracy.': 'A mistake or negligence at work.',
 'Czyste straty finansowe klienta.': 'Pure financial loss of a client.',
 'Czynności sprzed zawarcia polisy i zgłoszenia po jej końcu.': 'Work done before the policy started and claims made after it ends.',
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
