/*
 * DANE KONTAKTOWE I INFORMACJE O POŚREDNIKU
 * -----------------------------------------
 * To jedyne miejsce, w którym je wpisujesz. Strona sama wstawi je
 * w sekcji „Kontakt”, w stopce, w kalkulatorze, w PDF-ie i w polityce prywatności.
 *
 * Puste pole ('') = ta informacja się nie wyświetla.
 * Wpisuj tekst między apostrofami, np. telefon: '+48 600 100 200',
 */
window.MAGIK_DANE = {
  // Kontakt
  telefon: '',            // np. '+48 600 100 200'
  email: '',              // np. 'kontakt@twojadomena.pl'
  godziny: '',            // np. 'pon.–pt. 9:00–17:00'
  obszar: '',             // np. 'Spotkania w Krakowie i online'

  // Informacje o pośredniku (obowiązki informacyjne – sprawdź z umową agencyjną)
  imieNazwisko: 'Marcel Mazik',
  status: '',             // np. 'Agent ubezpieczeniowy' lub 'Multiagent ubezpieczeniowy'
  numerKNF: '',           // numer wpisu w rejestrze pośredników ubezpieczeniowych (KNF)
  towarzystwa: '',        // np. 'Działam w imieniu i na rzecz: TU A, TU B'
  firma: '',              // np. 'Magik przez Z Marcel Mazik, ul. Przykładowa 1, 00-000 Miasto'
  nip: ''                 // np. '1234567890'
};

/* Wstawianie danych na stronę – tego nie trzeba zmieniać. */
(() => {
  'use strict';
  const d = window.MAGIK_DANE;
  const clean = v => String(v || '').trim();
  const telHref = v => 'tel:' + v.replace(/[^\d+]/g, '');

  function fill() {
    const tel = clean(d.telefon), mail = clean(d.email);

    for (const el of document.querySelectorAll('[data-dane]')) {
      const key = el.dataset.dane, value = clean(d[key]);
      if (!value) { el.hidden = true; continue; }
      const target = el.querySelector('[data-wartosc]') || el;
      if (key === 'telefon' && el.tagName === 'A') el.href = telHref(value);
      if (key === 'email' && el.tagName === 'A') el.href = 'mailto:' + value;
      if (!el.hasAttribute('data-bez-tekstu')) target.textContent = value;
      el.hidden = false;
    }

    // Pokazuje elementy zależne od tego, czy jest jakikolwiek kontakt.
    const anyContact = Boolean(tel || mail);
    for (const el of document.querySelectorAll('[data-gdy-kontakt]')) el.hidden = !anyContact;
    for (const el of document.querySelectorAll('[data-gdy-brak-kontaktu]')) el.hidden = anyContact;

    // Ukrywa blok informacji o pośredniku, jeśli nic nie wpisano.
    for (const el of document.querySelectorAll('[data-blok-posrednika]')) {
      el.hidden = ![...el.querySelectorAll('[data-dane]')].some(x => !x.hidden);
    }
    for (const el of document.querySelectorAll('[data-rok]')) el.textContent = new Date().getFullYear();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fill);
  else fill();
})();
