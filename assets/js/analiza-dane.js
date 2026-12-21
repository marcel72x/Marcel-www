/*
 * ANALIZY POTRZEB (APK) – pytania dla czterech kafelków na stronie głównej.
 * Każda analiza: tytuł, wstęp i sekcje z pytaniami. Typy pytań:
 *   taknie – przyciski Tak / Nie
 *   wiele  – kilka pól do zaznaczenia (opcja „Nie” odznacza resztę)
 *   jeden  – wybór jednej z opcji
 *   tekst  – krótkie pole do wpisania
 *   data   – data
 * Pytania z „opcjonalne: true” nie liczą się do postępu.
 */
(() => {
  'use strict';
  const tn = (id, text) => ({id, text, typ:'taknie'});
  const na = (id, text, typ, extra={}) => ({id, text, typ, opcjonalne:true, ...extra});
  const zakresMniejszy = tn('mniejszy-zakres','Czy dopuszczasz mniejszy zakres ochrony w zamian za niższą składkę?');

  const analizy = {
    auto: {
      tytul:'Samochód', naglowek:'Analiza potrzeb: samochód',
      wstep:'Te same pytania zadaję klientom przed doborem OC i AC. Zaznacz odpowiedzi, a na końcu wyślij je do mnie albo pobierz dla siebie.',
      sekcje:[
        {tytul:'O samochodzie (opcjonalnie)', pytania:[
          na('auto-model','Marka i model','tekst',{placeholder:'np. Toyota Corolla'}),
          na('auto-rok','Rok produkcji','tekst',{placeholder:'np. 2019',inputmode:'numeric'}),
          na('auto-koniec','Kiedy kończy się obecna polisa?','data'),
          na('auto-leasing','Czy auto jest w leasingu lub na kredyt?','taknie')
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('auto-ac','Czy zależy Ci na odszkodowaniu, gdy auto zostanie uszkodzone, np. przez grad, spadające drzewo albo w wypadku z Twojej winy?'),
          tn('auto-kradziez','Czy zależy Ci na odszkodowaniu w przypadku kradzieży auta?'),
          tn('auto-ulica','Czy auto często parkuje na ulicy?'),
          tn('auto-czesto','Czy często jeździsz, szczególnie na dłuższych trasach lub w mieście?'),
          tn('auto-assistance','Czy zależy Ci na pomocy na drodze, np. przy awarii albo braku paliwa?'),
          tn('auto-nnw','Czy zależy Ci na odszkodowaniu za utratę zdrowia w wypadku, Twoją i pasażerów?'),
          {id:'auto-dodatki', typ:'wiele', text:'Czy zależy Ci na dodatkowej ochronie? Zaznacz, co Cię interesuje.',
            opcje:['Ubezpieczenie szyb','Ubezpieczenie opon','Ubezpieczenie kluczyków','Ochrona prawna','Przyczepa','Zielona karta','Auto zastępcze','Mini AC','GAP','Truck Assistance'], brak:'Nie, nic dodatkowego'},
          zakresMniejszy
        ]}
      ]
    },
    zycie: {
      tytul:'Życie i zdrowie', naglowek:'Analiza potrzeb: życie i zdrowie',
      wstep:'Te same pytania zadaję klientom przed doborem ubezpieczenia na życie. Zaznacz odpowiedzi, a na końcu wyślij je do mnie albo pobierz dla siebie.',
      sekcje:[
        {tytul:'O Tobie (opcjonalnie)', pytania:[
          na('zycie-rok','Rok urodzenia','tekst',{placeholder:'np. 1988',inputmode:'numeric'}),
          na('zycie-osoby','Ile osób jest na Twoim utrzymaniu?','jeden',{opcje:['Nikt','1','2','3 lub więcej']}),
          na('zycie-obecna','Czy masz już ubezpieczenie na życie (także z pracy)?','taknie')
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('zycie-kredyt','Czy masz kredyt hipoteczny i chcesz zabezpieczyć go polisą?'),
          tn('zycie-rodzina','Czy zależy Ci na finansowym zabezpieczeniu dzieci i rodziny?'),
          tn('zycie-sport','Czy jesteś osobą aktywną sportowo?'),
          tn('zycie-choroba','Czy zależy Ci na odszkodowaniu w razie poważnej choroby (np. nowotwór, udar, zawał, inwalidztwo)?'),
          tn('zycie-oszczedzanie','Czy zależy Ci na odkładaniu pieniędzy na przyszłość (emerytura, marzenia, inwestycja)?'),
          tn('zycie-zwrot','Czy chcesz odzyskać część wpłaconych składek po zakończeniu polisy? (ta opcja jest droższa)'),
          tn('zycie-rodzinne','Czy zależy Ci na świadczeniach rodzinnych?'),
          {id:'zycie-dodatki', typ:'wiele', text:'Czy zależy Ci na dodatkowej ochronie? Zaznacz, co Cię interesuje.',
            opcje:['Pobyt w szpitalu','Poważne zachorowanie','Śmierć rodzica','Śmierć w wypadku komunikacyjnym','Śmierć w nieszczęśliwym wypadku','Śmierć dziecka','Śmierć małżonka'], brak:'Nie, nic dodatkowego'},
          zakresMniejszy
        ]}
      ]
    },
    dom: {
      tytul:'Dom i mieszkanie', naglowek:'Analiza potrzeb: dom i mieszkanie',
      wstep:'Te same pytania zadaję klientom przed doborem polisy na dom lub mieszkanie. Zaznacz odpowiedzi, a na końcu wyślij je do mnie albo pobierz dla siebie.',
      sekcje:[
        {tytul:'O nieruchomości (opcjonalnie)', pytania:[
          na('dom-rodzaj','Co chcesz ubezpieczyć?','jeden',{opcje:['Mieszkanie','Dom','Dom w budowie']}),
          na('dom-metraz','Powierzchnia (m²)','tekst',{placeholder:'np. 65',inputmode:'numeric'}),
          na('dom-rok','Rok budowy','tekst',{placeholder:'np. 2005',inputmode:'numeric'}),
          na('dom-koniec','Kiedy kończy się obecna polisa?','data')
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('dom-wyposazenie','Czy zależy Ci na odszkodowaniu, gdy zniszczeniu ulegnie wyposażenie (meble, sprzęt, ubrania)?'),
          tn('dom-wynajem','Czy mieszkanie lub dom jest przeznaczone na wynajem?'),
          tn('dom-szeregowa','Czy to zabudowa szeregowa?'),
          tn('dom-kredyt','Czy mieszkanie lub dom jest objęte kredytem hipotecznym?'),
          tn('dom-powodz','Czy nieruchomość jest na terenie zagrożonym powodzią?'),
          tn('dom-kradziez','Czy zależy Ci na odszkodowaniu za kradzież lub zniszczenie (dewastację) nieruchomości?'),
          tn('dom-pusta','Czy nieruchomość często stoi pusta przez dłuższy czas?'),
          tn('dom-oc','Czy zależy Ci na pokryciu szkód wyrządzonych innym, np. zalanie sąsiada, potrącenie kogoś rowerem, szkoda zrobiona przez dziecko lub psa?'),
          tn('dom-assistance','Czy zależy Ci na pomocy fachowców przy awarii, np. hydraulika, elektryka, ślusarza, a także lekarza?'),
          zakresMniejszy
        ]}
      ]
    }
  };

  // Firma: tymczasowo pytania z Mapy potrzeb (needs-core.js), dopóki nie przyjdą pytania z APK towarzystwa.
  const core = globalThis.MgzNeeds;
  const zMapy = (ids) => core ? core.areas.filter(a=>ids.includes(a.id)).map(a=>({tytul:a.title, pytania:a.questions.map(q=>tn(q.id,q.text))})) : [];
  analizy.firma = {tytul:'Firma', naglowek:'Analiza potrzeb: firma',
    wstep:'Pytania o majątek, odpowiedzialność i ludzi w Twojej firmie. Przy każdym zaznacz Tak lub Nie, a na końcu wyślij odpowiedzi do mnie albo pobierz dla siebie.',
    sekcje:zMapy(['firma','odpowiedzialnosc','pracownicy','transport'])};

  globalThis.MgzAnalizy = analizy;
})();
