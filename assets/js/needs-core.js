(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.MgzNeeds = api;
})(globalThis, function () {
  'use strict';
  // Obszary ochrony i pytania Mapy potrzeb. Każde pytanie ma własny temat do wyniku:
  // title (nagłówek), what (dlaczego to ważne), ask (co sprawdzić lub przygotować przed rozmową).
  // Dodanie pytania = dopisanie jednego wiersza. Liczniki na stronie głównej trzeba wtedy poprawić ręcznie.
  const q = (id, text, title, what, ask) => ({id, text, title, what, ask});
  const areas = [
    {id:'zycie', title:'Życie i rodzina', hint:'bliscy, kredyt, dzieci', questions:[
      q('dependants','Ktoś utrzymuje się z mojego dochodu (partner, dzieci, rodzice)','Ochrona życia dla bliskich','Sprawdź, ile pieniędzy potrzebowaliby bliscy, gdyby zabrakło Twojego dochodu, i na jak długo.','Miesięczne wydatki domu, posiadane polisy na życie (także z pracy) i kogo chcesz wskazać do wypłaty.'),
      q('loan','Spłacam kredyt hipoteczny lub inny duży kredyt','Kredyt a ochrona życia','Ustal, czy bliscy poradziliby sobie z ratami. Polisa proponowana przez bank i polisa indywidualna mogą działać inaczej.','Pozostały kapitał, okres kredytu, wymagania banku co do polisy i możliwość cesji na bank.'),
      q('children','Mam dzieci i chcę zabezpieczyć je na wypadek choroby lub wypadku','Ochrona dzieci','Polisy dla dzieci mogą obejmować poważne choroby, pobyt w szpitalu, następstwa wypadków lub osierocenie.','Co dziecko ma już w szkole lub z polisy rodzica, wysokość świadczeń i okresy karencji.'),
      q('group-only','Moje ubezpieczenie na życie mam tylko z pracy','Ochrona niezależna od pracodawcy','Polisa grupowa zwykle kończy się razem z zatrudnieniem i ma ograniczone sumy.','Sumy z polisy grupowej, możliwość kontynuacji po odejściu z pracy i to, co dokładnie obejmuje.')
    ]},
    {id:'zdrowie', title:'Zdrowie i dochód', hint:'leczenie, choroby, niezdolność do pracy', questions:[
      q('income','Mój budżet zależy od dochodu z pracy','Przerwa w dochodach','Sprawdź, co pokryłaby rezerwa, gdyby wpływy z pracy ustały. Polisy różnie definiują niezdolność do pracy.','Okres oczekiwania na wypłatę, jej długość, definicja niezdolności do pracy i wyłączenia.'),
      q('private-care','Chcę szybszego dostępu do lekarzy specjalistów i badań','Prywatna opieka medyczna','Pakiety medyczne różnią się listą specjalistów, badań i placówek. Ważne jest, gdzie realnie się leczysz.','Placówki w Twojej okolicy, limity badań, karencje i możliwość dołączenia rodziny.'),
      q('critical','Chcę mieć pieniądze na wypadek poważnej choroby (np. nowotworu, zawału)','Poważne zachorowania','Wypłata po rozpoznaniu choroby pomaga pokryć leczenie i życie w czasie rekonwalescencji.','Lista chorób i ich definicje, karencja, wysokość wypłaty i czy obejmuje nawrót.'),
      q('hospital','Chcę świadczenia za pobyt w szpitalu lub operację','Szpital i operacje','Świadczenie za dzień w szpitalu lub za operację to dodatkowe pieniądze na czas leczenia.','Od którego dnia płatny jest pobyt, lista operacji, limity dni i wyłączenia.'),
      q('accident','Uprawiam sport, pracuję fizycznie lub dużo jeżdżę (ryzyko wypadku)','Następstwa nieszczęśliwych wypadków (NNW)','NNW wypłaca pieniądze za trwały uszczerbek, leczenie lub rehabilitację po wypadku.','Tabela uszczerbków, wyłączenia dla sportów i pracy fizycznej, zwrot kosztów rehabilitacji.'),
      q('abroad-care','Chcę mieć dostęp do leczenia za granicą w ciężkich chorobach','Leczenie za granicą','Niektóre polisy organizują i opłacają leczenie w zagranicznych klinikach przy najcięższych chorobach.','Lista chorób, limit kosztów, kraje i kto organizuje leczenie.')
    ]},
    {id:'oszczedzanie', title:'Oszczędzanie i emerytura', hint:'IKE, IKZE, kapitał dla dziecka', questions:[
      q('retirement','Myślę o dodatkowych pieniądzach na emeryturę','Emerytura, IKE i IKZE','IKE i IKZE dają korzyści podatkowe, ale mają roczne limity wpłat i zasady wypłaty.','Roczne limity wpłat, ulga podatkowa w IKZE, koszty, dostęp do pieniędzy przed emeryturą.'),
      q('child-capital','Chcę odkładać na start dziecka (studia, mieszkanie)','Kapitał dla dziecka','Regularne odkładanie na dziecko można połączyć z ochroną na wypadek śmierci rodzica.','Docelowa kwota i termin, koszty, gwarancja wypłaty i co się stanie, gdy przestaniesz wpłacać.'),
      q('savings','Odkładam regularnie na inny cel długoterminowy','Oszczędzanie na dłuższy cel','Oddziel potrzebę ochrony życia od celu oszczędnościowego. Porównaj wpłaty, dostęp do pieniędzy i skutki rezygnacji.','Które świadczenia są gwarantowane, jakie są koszty, termin wypłaty i wartość wykupu.'),
      q('old-policy','Mam starą polisę inwestycyjną lub oszczędnościową i nie wiem, co z nią zrobić','Przegląd starej polisy','Stare polisy z funduszami często mają wysokie opłaty. Przed decyzją warto policzyć skutki.','Ostatni wyciąg, wartość wykupu, opłaty i to, co stracisz przy rezygnacji.')
    ]},
    {id:'dom', title:'Dom i mieszkanie', hint:'mury, wyposażenie, najem, budowa', questions:[
      q('home-own','Mam własne mieszkanie lub dom','Mury i stałe elementy','Ustal, za ile odbudowałbyś dom lub mieszkanie dziś. Za niska suma oznacza niższą wypłatę.','Metraż, rok budowy, konstrukcja, zabezpieczenia i polisa do kredytu z cesją.'),
      q('contents','Mam w domu wartościowe wyposażenie, elektronikę lub biżuterię','Wyposażenie i cenne rzeczy','Polisy mają osobne limity na elektronikę, biżuterię i gotówkę oraz różne warunki kradzieży.','Spis i wartość rzeczy, limity dla cennych przedmiotów, rodzaj zamków i zabezpieczeń.'),
      q('liability','Chcę ochrony, gdy przypadkiem wyrządzę komuś szkodę (np. zaleję sąsiada)','OC w życiu prywatnym','OC prywatne pokrywa szkody wyrządzone innym przez Ciebie, domowników lub dzieci.','Kto jest objęty, zasięg (Polska, świat), suma gwarancyjna i udział własny.'),
      q('rent-out','Wynajmuję komuś mieszkanie','Mieszkanie na wynajem','Nie każda polisa mieszkaniowa obejmuje lokal wynajmowany innym. Ważne są też szkody wyrządzone przez najemcę.','Rodzaj najmu (długo czy krótkoterminowy), wyposażenie lokalu, OC najemcy i umowa najmu.'),
      q('renter','Sam wynajmuję mieszkanie jako lokator','Lokator: rzeczy i OC najemcy','Właściciel ubezpiecza zwykle tylko mury. Twoje rzeczy i szkody w lokalu to osobna sprawa.','Umowa najmu, wartość Twoich rzeczy i to, czego wymaga właściciel.'),
      q('build','Buduję lub generalnie remontuję dom','Dom w budowie lub remoncie','W trakcie budowy ryzyka są inne: kradzież materiałów, żywioły, szkody wobec sąsiadów.','Etap budowy, wartość materiałów na placu, zabezpieczenie terenu i OC inwestora.'),
      q('second-home','Mam domek letniskowy, działkę lub drugi dom','Domek letniskowy i drugi dom','Dom, w którym nikt stale nie mieszka, bywa ubezpieczany na innych zasadach.','Jak często tam bywasz, zabezpieczenia, ogrzewanie zimą i wyposażenie.')
    ]},
    {id:'pojazdy', title:'Samochód i inne pojazdy', hint:'OC, AC, assistance, GAP', questions:[
      q('vehicle','Mam samochód osobowy','OC i AC samochodu','OC jest obowiązkowe. AC chroni Twoje auto, a jego warunki bardzo się różnią.','Wartość auta, wariant naprawy (serwis czy kosztorys), udział własny i amortyzacja części.'),
      q('gap','Mam nowe auto albo auto w leasingu lub na kredyt','GAP, czyli ochrona wartości auta','GAP pokrywa różnicę między ceną z faktury a wypłatą z AC po kradzieży lub szkodzie całkowitej.','Wartość z faktury, rok produkcji, wymagania leasingu i okres ochrony.'),
      q('assistance','Dużo jeżdżę i liczę na holowanie oraz auto zastępcze','Assistance i auto zastępcze','Pakiety assistance różnią się limitem kilometrów holowania i dniami auta zastępczego.','Limit holowania, kraje, auto zastępcze po awarii czy tylko po wypadku.'),
      q('moto','Mam motocykl, skuter, quad lub przyczepę','Motocykl, skuter i przyczepa','Te pojazdy mają własne warunki OC i AC, często sezonowe.','Sezon jazdy, miejsce parkowania, zabezpieczenia i wartość pojazdu.'),
      q('camper-boat','Mam kampera, łódź lub jacht','Kamper, łódź i jacht','Kamper łączy ryzyka auta i mieszkania. Łódź lub jacht wymaga osobnej polisy.','Wartość, akwen lub kraje podróży, miejsce postoju i wyposażenie.')
    ]},
    {id:'podroze', title:'Podróże i sport', hint:'wyjazdy, narty, rezygnacja', questions:[
      q('travel','Wyjeżdżam za granicę','Koszty leczenia za granicą','Karta EKUZ nie pokrywa wszystkiego, a poza Unią nie działa. Leczenie i transport do kraju mogą być bardzo drogie.','Kierunek, suma kosztów leczenia, choroby przewlekłe i transport medyczny.'),
      q('sport','Jeżdżę na nartach lub uprawiam sporty ryzykowne','Narty i sporty','Wiele polis wyłącza sporty, jeżeli nie dokupisz rozszerzenia. Dotyczy też ratownictwa w górach.','Dokładna nazwa sportu, ratownictwo i poszukiwania, OC narciarza i sprzęt.'),
      q('cancel','Kupuję drogie wycieczki lub bilety z dużym wyprzedzeniem','Rezygnacja z podróży','Ubezpieczenie kosztów rezygnacji zwraca pieniądze, gdy musisz odwołać wyjazd z ważnego powodu.','Termin zakupu polisy, lista powodów rezygnacji i procent zwrotu.'),
      q('yearly','Wyjeżdżam kilka razy w roku','Polisa roczna na wyjazdy','Przy częstych wyjazdach polisa roczna bywa wygodniejsza niż kupowanie każdej osobno.','Maksymalna długość jednego wyjazdu, kraje, sporty i rodzina.'),
      q('work-abroad','Pracuję za granicą, także fizycznie','Praca za granicą','Zwykłe polisy turystyczne często wyłączają pracę fizyczną.','Kraj, rodzaj pracy, długość pobytu i to, co zapewnia pracodawca.')
    ]},
    {id:'zwierzeta', title:'Zwierzęta', hint:'weterynarz, OC za psa', questions:[
      q('pet-vet','Mam psa lub kota i chcę mieć pokryte koszty weterynarza','Leczenie zwierząt','Polisy dla zwierząt pokrywają część kosztów leczenia i zabiegów.','Wiek i rasa zwierzęcia, limity, karencja i wyłączone choroby.'),
      q('dog-liability','Mam psa, który mógłby komuś wyrządzić szkodę','OC za psa','Szkody wyrządzone przez psa obejmuje OC prywatne, ale nie zawsze dla każdej rasy.','Rasa, czy OC w życiu prywatnym obejmuje psa i wysokość sumy.')
    ]},
    {id:'prawo', title:'Prawo i internet', hint:'ochrona prawna, oszustwa w sieci', questions:[
      q('legal','Chcę mieć pomoc prawnika w sporach (np. z pracodawcą, sprzedawcą, sąsiadem)','Ochrona prawna','Polisa ochrony prawnej pokrywa porady i koszty sporu, w tym prawnika i sądu.','Jakie spory są objęte, limit kosztów, okres karencji i swoboda wyboru prawnika.'),
      q('cyber-private','Płacę i robię zakupy w internecie, obawiam się oszustw','Ochrona w internecie','Ubezpieczenie może pomóc po kradzieży tożsamości, oszustwie przy zakupach lub hejcie.','Zakres sytuacji, limity zwrotu, pomoc informatyka i prawnika.'),
      q('cards','Chcę ochrony na wypadek kradzieży karty, telefonu lub dokumentów','Karty, telefon i dokumenty','Pomoc po utracie dokumentów i zwrot nieautoryzowanych transakcji to osobne ryzyka.','Limity, czas na zgłoszenie, czy obejmuje telefon i jego naprawę.')
    ]},
    {id:'zawod', title:'Praca i zawód', hint:'OC zawodowe, OC pracownika', questions:[
      q('prof-liability','Wykonuję zawód z obowiązkowym OC (np. lekarz, adwokat, księgowy, pośrednik)','OC zawodowe','Ustawowa suma OC bywa za niska przy dużych zleceniach. Można ją podnieść polisą nadwyżkową.','Obecna polisa, suma gwarancyjna, wartość typowych zleceń i zakres czynności.'),
      q('employee-oc','Jako pracownik mogę wyrządzić szkodę pracodawcy (np. kierownik, kierowca, nauczyciel)','OC pracownika','Pracownik może odpowiadać za szkodę do trzykrotności pensji, a przy powierzonym mieniu nawet więcej.','Stanowisko, wynagrodzenie, powierzone mienie i auto służbowe.'),
      q('manager','Zarządzam nieruchomościami lub wspólnotą mieszkaniową','OC zarządcy nieruchomości','Zarządca ma obowiązkowe OC, a wspólnota potrzebuje też ochrony budynku i części wspólnych.','Licencja, liczba nieruchomości, polisy wspólnoty i suma OC.')
    ]},
    {id:'firma', title:'Firma: majątek i przestoje', hint:'mienie, sprzęt, towar, budowy', questions:[
      q('business','Prowadzę firmę lub pracuję na własny rachunek','Majątek firmy','Oddziel szkody w majątku firmy od roszczeń innych osób i skutków przerwy w działalności.','Profil działalności, lokal, wartość majątku, obroty w przedziałach i obecne polisy.'),
      q('equipment','Firma ma drogi sprzęt, maszyny lub elektronikę','Sprzęt i maszyny','Elektronikę i maszyny można ubezpieczyć od awarii i przepięć, nie tylko od pożaru i kradzieży.','Spis i wartość sprzętu, wiek, praca w terenie i serwis.'),
      q('stock','Mam towar, magazyn lub lokal z zapasami','Towar i zapasy','Wartość zapasów zmienia się w ciągu roku. Za niska suma obniży wypłatę.','Średnia i maksymalna wartość towaru, zabezpieczenia magazynu i rodzaj towaru.'),
      q('downtime','Przestój po pożarze lub awarii byłby dla firmy groźny','Utrata zysku po przestoju','Ubezpieczenie utraty zysku pokrywa stałe koszty i utracony zysk, gdy firma stoi po szkodzie.','Stałe koszty miesięczne, czas potrzebny na odbudowę i zależność od jednego miejsca.'),
      q('construction','Firma realizuje budowy lub montaże','Budowy i montaże (CAR/EAR)','Ubezpieczenie budowy lub montażu chroni obiekt w trakcie prac i odpowiedzialność wobec innych.','Wartość kontraktu, czas trwania, wymagania inwestora i sprzęt na budowie.')
    ]},
    {id:'odpowiedzialnosc', title:'Firma: odpowiedzialność i finanse', hint:'OC firmy, D&O, cyber, gwarancje', questions:[
      q('oc-business','Klienci mogą ponieść szkodę przez moją usługę lub produkt','OC działalności i produktu','OC firmy pokrywa szkody wyrządzone klientom i innym osobom. Wady produktu to często osobne rozszerzenie.','Rodzaj usług i produktów, obroty, eksport, umowy z klientami i suma gwarancyjna.'),
      q('directors','Jestem w zarządzie lub odpowiadam za decyzje spółki','Odpowiedzialność zarządu (D&O)','Członek zarządu może odpowiadać własnym majątkiem. To odrębny temat od zwykłego OC firmy.','Kto jest osobą ubezpieczoną, koszty obrony, limity i najważniejsze wyłączenia.'),
      q('data','Firma zależy od systemów lub danych klientów','Cyberbezpieczeństwo firmy','Atak hakerski lub wyciek danych to koszty przywracania systemów, przestoju i roszczeń klientów.','Wymagane zabezpieczenia, kopie zapasowe, pomoc po incydencie i limity.'),
      q('guarantees','Startuję w przetargach lub potrzebuję wadium albo gwarancji wykonania','Gwarancje ubezpieczeniowe','Gwarancja z towarzystwa może zastąpić gotówkę zamrożoną jako wadium lub zabezpieczenie kontraktu.','Rodzaj gwarancji, wartość kontraktów, dokumenty finansowe firmy.'),
      q('receivables','Sprzedaję z odroczonym terminem płatności','Ubezpieczenie należności','Polisa chroni przed niezapłaconymi fakturami, gdy kontrahent przestanie płacić.','Obroty z odroczoną płatnością, liczba odbiorców, terminy i dotychczasowe straty.')
    ]},
    {id:'pracownicy', title:'Firma: pracownicy', hint:'grupowe, NNW, kluczowe osoby', questions:[
      q('staff','Zatrudniam zespół i chcę dać mu ubezpieczenie na życie','Grupowe ubezpieczenie na życie','Polisa grupowa to benefit dla zespołu. Warto sprawdzić, czego ludzie naprawdę potrzebują.','Liczba osób, zasady przystąpienia, kto płaci składkę i kontynuacja po odejściu.'),
      q('staff-health','Chcę dać pracownikom prywatną opiekę medyczną','Opieka medyczna dla pracowników','Pakiety firmowe różnią się zakresem, a ich koszt zależy od liczby osób.','Liczba osób, lokalizacje, rodziny pracowników i obecny pakiet.'),
      q('staff-nnw','Pracownicy pracują fizycznie lub w terenie','NNW pracowników','Świadczenie z ZUS po wypadku przy pracy bywa niewystarczające.','Rodzaj pracy, liczba osób i obecne ubezpieczenia.'),
      q('key-person','Firma zależy od jednej lub kilku kluczowych osób','Kluczowa osoba i wspólnicy','Śmierć lub choroba wspólnika może zatrzymać firmę. Polisa daje pieniądze na przetrwanie lub wykup udziałów.','Kto jest kluczowy, umowa spółki i wartość udziałów.'),
      q('business-travel','Pracownicy wyjeżdżają służbowo za granicę','Podróże służbowe','Roczna polisa dla firmy obejmuje wszystkie wyjazdy pracowników.','Liczba wyjazdów, kraje, rodzaj pracy i sprzęt zabierany w podróż.')
    ]},
    {id:'transport', title:'Transport i flota', hint:'flota, przewoźnik, ładunek', questions:[
      q('fleet','Firma ma kilka lub więcej pojazdów','Flota pojazdów','Przy kilku autach polisa flotowa upraszcza obsługę i może być tańsza.','Lista pojazdów, historia szkód, kierowcy i sposób użytkowania.'),
      q('carrier','Przewożę towary jako przewoźnik (kraj lub zagranica)','OC przewoźnika','Przewoźnik odpowiada za utratę lub uszkodzenie ładunku. Za granicą obowiązują zasady konwencji CMR.','Rodzaj towarów, kraje, wartość ładunku na aucie, parkingi i zabezpieczenia.'),
      q('cargo','Wysyłam lub odbieram cenne ładunki','Ubezpieczenie ładunku (cargo)','Odpowiedzialność przewoźnika jest ograniczona. Cargo chroni pełną wartość Twojego towaru.','Wartość i rodzaj towaru, trasy, środki transportu i liczba wysyłek.'),
      q('forwarder','Organizuję transport jako spedytor','OC spedytora','Spedytor odpowiada za błędy w organizacji transportu i wybór przewoźnika.','Obroty, rodzaj zleceń, kraje i umowy z przewoźnikami.')
    ]},
    {id:'rolnictwo', title:'Gospodarstwo rolne', hint:'OC rolnika, uprawy, zwierzęta, maszyny', questions:[
      q('farm','Prowadzę gospodarstwo rolne','Obowiązkowe ubezpieczenia rolnika','Rolnik ma obowiązkowe OC i ubezpieczenie budynków. Ich sumy warto dopasować do wartości.','Powierzchnia gospodarstwa, budynki i ich wartość, obecne polisy.'),
      q('crops','Mam uprawy (np. zboża, rzepak, sady)','Uprawy','Ubezpieczenie upraw chroni przed gradem, przymrozkami czy suszą. Do składki często jest dopłata państwa.','Rodzaj i powierzchnia upraw, spodziewany plon i ryzyka w Twojej okolicy.'),
      q('livestock','Hoduję zwierzęta gospodarskie','Zwierzęta gospodarskie','Polisa może obejmować padnięcie zwierząt lub ubój z konieczności.','Gatunek, liczba i wartość zwierząt oraz warunki chowu.'),
      q('farm-machines','Mam ciągniki, kombajny lub inne maszyny rolnicze','Maszyny rolnicze','Ciągnik ma obowiązkowe OC, a maszyny można chronić także od kradzieży i uszkodzeń.','Lista maszyn, wartość, miejsce garażowania.'),
      q('farm-property','Przechowuję w gospodarstwie zbiory, nawozy lub sprzęt','Mienie w gospodarstwie','Zbiory, środki do produkcji i sprzęt w budynkach nie są objęte obowiązkową polisą budynków.','Wartość zapasów w ciągu roku i miejsce przechowywania.')
    ]}
  ];
  const ANSWERS = ['need','have','no'];
  const questionCount = areas.reduce((n,a)=>n+a.questions.length,0);
  const costs = {'0-3000':[0,3000], '3000-6000':[3000,6000], '6000-10000':[6000,10000], '10000-20000':[10000,20000], '20000-open':[20000,null]};
  const reserves = {'0-0':[0,0], '0-5000':[0,5000], '5000-20000':[5000,20000], '20000-50000':[20000,50000], '50000-open':[50000,null]};
  const amount = new Intl.NumberFormat('pl-PL', {maximumFractionDigits:0,useGrouping:'always'});
  function scenario(costKey, reserveKey, months) {
    if (!Object.hasOwn(costs,costKey) || !Object.hasOwn(reserves,reserveKey) || ![3,6,12].includes(months)) return null;
    const cost=costs[costKey], reserve=reserves[reserveKey];
    const low=reserve[1]===null ? 0 : Math.max(0,cost[0]*months-reserve[1]);
    const high=cost[1]===null ? null : Math.max(0,cost[1]*months-reserve[0]);
    const format = high===null ? (low===0 ? 'Nie można wyznaczyć skończonego przedziału' : 'co najmniej '+amount.format(low)+' zł') : low===high ? amount.format(high)+' zł' : amount.format(low)+'–'+amount.format(high)+' zł';
    return {months, low, high, format, explanation:'Wydatki × liczba miesięcy − oszczędności, bez schodzenia poniżej zera. Scenariusz bez dochodu, świadczeń, inflacji ani nowych kosztów. To nie jest sugerowana suma ubezpieczenia.'};
  }
  // answers: {questionId: 'need'|'have'|'no'}. Zwraca tematy do omówienia i do przeglądu, w kolejności obszarów.
  function assess(answers, costKey, reserveKey, months) {
    const given = answers && typeof answers==='object' ? answers : {};
    const need=[], have=[];
    for (const area of areas) for (const question of area.questions) {
      const value = Object.hasOwn(given,question.id) ? given[question.id] : null;
      const item = {area:area.title, title:question.title, what:question.what, ask:question.ask};
      if (value==='need') need.push(item); else if (value==='have') have.push(item);
    }
    return {need, have, scenario:scenario(costKey,reserveKey,months)};
  }
  return Object.freeze({areas,ANSWERS,questionCount,assess,scenario,disclaimer:'To materiał edukacyjny, nie oferta, kalkulacja składki, rekomendacja konkretnego produktu ani formalna analiza wymagań i potrzeb klienta. Sprawdź warunki i wyłączenia ochrony w aktualnych dokumentach produktu.'});
});
