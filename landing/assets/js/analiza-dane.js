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
      tytul:'Samochód', opis:'OC, AC, assistance, dodatki', naglowek:'Analiza potrzeb: samochód',
      wstep:'Te same pytania zadaję klientom przed doborem OC i AC. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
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
      tytul:'Życie i zdrowie', opis:'kredyt, rodzina, choroby, oszczędzanie', naglowek:'Analiza potrzeb: życie i zdrowie',
      wstep:'Te same pytania zadaję klientom przed doborem ubezpieczenia na życie. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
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
    firma: {
      tytul:'Firma', opis:'OC firmy, majątek, pojazdy, cyber', naglowek:'Analiza potrzeb: firma',
      wstep:'Te same pytania zadaję firmom przed doborem ubezpieczenia działalności. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
      sekcje:[
        {tytul:'O firmie (opcjonalnie)', pytania:[
          na('firma-branza','Czym zajmuje się firma?','tekst',{placeholder:'np. usługi remontowe'}),
          na('firma-osoby','Ile osób pracuje w firmie?','jeden',{opcje:['Tylko ja','2–9','10–49','50 i więcej']}),
          na('firma-koniec','Kiedy kończy się obecna polisa?','data')
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('firma-oc','Czy zależy Ci na pokryciu kosztów szkód wyrządzonych innym w ramach prowadzonej działalności?'),
          tn('firma-budynki','Czy zależy Ci na odszkodowaniu w razie zniszczenia budynków firmowych i maszyn?'),
          tn('firma-wyposazenie','Czy zależy Ci na odszkodowaniu w razie zniszczenia lub kradzieży wyposażenia (sprzęt komputerowy, meble)?'),
          tn('firma-pojazdy','Czy zależy Ci na odszkodowaniu w razie zniszczenia lub kradzieży pojazdów?'),
          tn('firma-cyber','Czy zależy Ci na odszkodowaniu w razie ataku hakerskiego na systemy informatyczne firmy?'),
          zakresMniejszy
        ]}
      ]
    },
    podroze: {
      tytul:'Podróże', opis:'leczenie, sport, rezygnacja', naglowek:'Analiza potrzeb: podróż',
      wstep:'Te same pytania zadaję klientom przed doborem ubezpieczenia na wyjazd. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
      sekcje:[
        {tytul:'O wyjeździe (opcjonalnie)', pytania:[
          na('podroz-kierunek','Dokąd jedziesz?','jeden',{opcje:['Polska','Europa','Poza Europą','USA lub Kanada']}),
          na('podroz-osoby','Ile osób jedzie?','jeden',{opcje:['1','2','3–4','5 i więcej']}),
          na('podroz-termin','Kiedy wyjazd i na ile dni?','tekst',{placeholder:'np. luty, 7 dni'})
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('podroz-nnw','Czy zależy Ci na odszkodowaniu za utratę zdrowia w razie wypadku w czasie podróży (tzw. uszczerbek na zdrowiu)?'),
          tn('podroz-medyczna','Czy zależy Ci na pomocy służb medycznych w razie wypadku?'),
          tn('podroz-szczegolne','Czy wśród podróżujących są osoby z chorobami przewlekłymi, kobiety w ciąży lub seniorzy?'),
          tn('podroz-sport','Czy w czasie podróży będziecie uprawiać sporty niebezpieczne (np. narciarstwo, lotniarstwo, nurkowanie)?'),
          tn('podroz-oc','Czy zależy Ci na odszkodowaniu, gdy w podróży uszkodzisz czyjeś mienie lub zdrowie?'),
          tn('podroz-rezygnacja','Czy zależy Ci na zwrocie kosztów w razie rezygnacji z podróży?'),
          zakresMniejszy
        ]}
      ]
    },
    'oc-zawodowe': {
      tytul:'OC zawodowe', opis:'błędy w pracy, straty finansowe', naglowek:'Analiza potrzeb: OC zawodowe',
      wstep:'Te same pytania zadaję klientom przed doborem OC zawodowego lub OC pracownika. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
      sekcje:[
        {tytul:'O Twojej pracy (opcjonalnie)', pytania:[
          na('ocz-zawod','Jaki zawód wykonujesz?','tekst',{placeholder:'np. księgowa, lekarz, kierownik budowy'}),
          na('ocz-forma','Jak pracujesz?','jeden',{opcje:['Na etacie','Własna działalność','Spółka']}),
          na('ocz-koniec','Kiedy kończy się obecna polisa?','data')
        ]},
        {tytul:'Zakres ochrony', pytania:[
          tn('ocz-blad','Czy zależy Ci na ochronie w przypadku błędu lub zaniedbania podczas wykonywania zawodu?'),
          tn('ocz-straty','Czy oczekujesz ochrony także przy roszczeniach o czyste straty finansowe (np. klient stracił wyłącznie pieniądze)?'),
          tn('ocz-wstecz','Czy polisa ma obejmować czynności wykonane w przeszłości (retroaktywność) lub dawać czas na zgłoszenie roszczeń po zakończeniu umowy?')
        ]},
        {tytul:'Dodatkowo (opcjonalnie)', pytania:[
          na('ocz-obowiazkowe','Czy Twój zawód ma obowiązkowe OC (np. lekarz, adwokat, księgowy, architekt)?','taknie'),
          na('ocz-pracownik','Czy pracujesz na etacie i chcesz ochrony za szkody wyrządzone pracodawcy?','taknie'),
          na('ocz-mienie','Czy masz powierzone mienie, np. auto służbowe, sprzęt lub kasę?','taknie'),
          na('ocz-zagranica','Czy pracujesz także za granicą lub dla zagranicznych klientów?','taknie')
        ]}
      ]
    },
    dom: {
      tytul:'Dom i mieszkanie', opis:'wyposażenie, kradzież, OC, assistance', naglowek:'Analiza potrzeb: dom i mieszkanie',
      wstep:'Te same pytania zadaję klientom przed doborem polisy na dom lub mieszkanie. Zaznacz odpowiedzi, a na końcu pobierz podsumowanie w PDF.',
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

  globalThis.MgzAnalizy = analizy;
})();
