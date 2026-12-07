(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.MgzNeeds = api;
})(globalThis, function () {
  'use strict';
  const themes = [
    {id:'life', when:['dependants','loan'], title:'Życie i zobowiązania', what:'Jeżeli ktoś liczy na Twój dochód albo spłacasz kredyt, sprawdź, jaki koszt pozostałby bliskim i przez jaki czas.', ask:'Pozostały kapitał kredytu, bieżące polisy, zasady cesji dla banku i wypłat dla wskazanych osób.'},
    {id:'income', when:['income'], title:'Przerwa w dochodach', what:'Sprawdź, co pokryłaby rezerwa, gdyby wpływy z pracy ustały czasowo. Polisy mogą inaczej definiować niezdolność do pracy.', ask:'Okres oczekiwania na wypłatę, jej długość, definicja niezdolności do pracy i możliwe wyłączenia.'},
    {id:'health', when:['health'], title:'Zdrowie i następstwa wypadku', what:'Dostęp do usług medycznych, wypłata po rozpoznaniu choroby i świadczenie po wypadku to różne rodzaje ochrony.', ask:'Zakres świadczeń, limity, karencje i wcześniejsze umowy. Nie wpisuj danych medycznych do tego narzędzia.'},
    {id:'savings', when:['savings'], title:'Oszczędzanie na dłuższy cel', what:'Oddziel potrzebę ochrony życia od celu oszczędnościowego. Porównaj regularne wpłaty, dostęp do pieniędzy i skutki rezygnacji.', ask:'Które świadczenia są gwarantowane, jakie są koszty, termin wypłaty i wartość wykupu przed terminem.'},
    {id:'property', when:['property'], title:'Mieszkanie, dom i wyposażenie', what:'Ustal, czy potrzebujesz ochrony murów, wyposażenia czy obu. Przy najmie podziel sprawy właściciela i lokatora.', ask:'Wartość odtworzenia lub inna podstawa rozliczenia, zalanie, przepięcie, kradzież, limity i obowiązki najemcy.'},
    {id:'private-liability', when:['liability','property'], title:'Odpowiedzialność prywatna', what:'Sprawdź, w jakich sytuacjach ochrona obejmuje szkody wyrządzone osobom trzecim, np. sąsiadom.', ask:'Szkody najemcy, inni domownicy, zasięg terytorialny, limity i udział własny.'},
    {id:'auto', when:['vehicle'], title:'Pojazd i pomoc w podróży', what:'Ustal osobno potrzebę OC, ochrony własnego pojazdu i pomocy w razie awarii.', ask:'Planowane użytkowanie pojazdu, szczególnie zawodowe, sposób naprawy, udział własny, holowanie i pojazd zastępczy.'},
    {id:'travel', when:['travel'], title:'Wyjazd zagraniczny', what:'Sprawdź koszty leczenia, pomoc za granicą i sytuacje, w których wyjazd może stać się droższy niż planowano.', ask:'Kierunek, planowane aktywności, transport medyczny, limity oraz warunki rezygnacji, jeżeli jest potrzebna.'},
    {id:'farm', when:['farm'], title:'Gospodarstwo rolne', what:'Rozpisz osobno odpowiedzialność, budynki, sprzęt, uprawy i ewentualne przerwy w działalności. Sprawdź, które obowiązki dotyczą Twojego gospodarstwa.', ask:'Wykaz majątku, umowy już zawarte, warunki terytorialne i wyłączenia dla typowych ryzyk w gospodarstwie.'},
    {id:'business', when:['business','staff','directors','data','fleet'], title:'Firma, majątek i ciągłość pracy', what:'Oddziel szkody we własnym majątku od roszczeń innych osób i skutków przerwy w działalności.', ask:'Profil działalności, obroty w przedziałach, zawarte umowy, limity OC i zakres utraty przychodów.'},
    {id:'staff', when:['staff'], title:'Zespół i świadczenia grupowe', what:'Sprawdź, czego pracownicy potrzebują i co już obejmują istniejące świadczenia.', ask:'Zasady przystąpienia, dobrowolność, koszty, zakres ochrony i możliwość kontynuacji po odejściu z pracy.'},
    {id:'directors', when:['directors'], title:'Zarząd i odpowiedzialność osób decyzyjnych (D&O)', what:'Sprawdź ochronę związaną z decyzjami osób zarządzających. To odrębny temat od zwykłego OC firmy.', ask:'Kto jest osobą ubezpieczoną, kiedy zgłosić roszczenie, koszty obrony, limity i najważniejsze wyłączenia.'},
    {id:'data', when:['data'], title:'Dane i incydenty cyfrowe', what:'Ustal, co byłoby największym kosztem po utracie dostępu do danych lub systemów.', ask:'Wymagane zabezpieczenia, pomoc po incydencie, przywracanie danych, przerwy i limity ochrony.'},
    {id:'fleet', when:['fleet'], title:'Flota, transport i ładunek', what:'Ochrona floty, odpowiedzialność przewoźnika i ubezpieczenie ładunku odpowiadają na różne potrzeby.', ask:'Rodzaj przewozu, kraje, wartości typowych ładunków, postoje oraz zakres posiadanej ochrony.'}
  ];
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
  function assess(flags, costKey, reserveKey, months) {
    const chosen = new Set(Array.isArray(flags) ? flags : []);
    return { themes:themes.filter(theme=>theme.when.some(flag=>chosen.has(flag))), scenario:scenario(costKey,reserveKey,months) };
  }
  return Object.freeze({assess,scenario,disclaimer:'To materiał edukacyjny, nie oferta, kalkulacja składki, rekomendacja konkretnego produktu ani formalna analiza wymagań i potrzeb klienta. Sprawdź warunki i wyłączenia ochrony w aktualnych dokumentach produktu.'});
});
