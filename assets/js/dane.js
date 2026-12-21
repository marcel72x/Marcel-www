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
  telefon: '+48 664 604 320',
  email: 'marcelmazik@gmail.com',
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

/* Okienko kontaktu: klik w „Zadzwoń” albo „Napisz” pokazuje numer lub e-mail
   w okienku w stylu strony (z przyciskami „Zadzwoń teraz” / „Napisz e-mail” i „Kopiuj”). */
(() => {
  'use strict';
  const lang = (document.documentElement.lang || 'pl').slice(0, 2);
  const T = {
    pl: {tel: 'Zadzwoń', mail: 'Napisz', telGo: 'Zadzwoń teraz', mailGo: 'Napisz e-mail', copy: 'Kopiuj', copied: 'Skopiowano', close: 'Zamknij',
         telInfo: 'Mój numer telefonu:', mailInfo: 'Mój adres e-mail:'},
    en: {tel: 'Call', mail: 'Write', telGo: 'Call now', mailGo: 'Send an email', copy: 'Copy', copied: 'Copied', close: 'Close',
         telInfo: 'My phone number:', mailInfo: 'My email address:'},
    de: {tel: 'Anrufen', mail: 'Schreiben', telGo: 'Jetzt anrufen', mailGo: 'E-Mail schreiben', copy: 'Kopieren', copied: 'Kopiert', close: 'Schließen',
         telInfo: 'Meine Telefonnummer:', mailInfo: 'Meine E-Mail-Adresse:'}
  }[lang] || null;
  if (!T || typeof HTMLDialogElement === 'undefined') return;

  let okno;
  function zbuduj() {
    okno = document.createElement('dialog');
    okno.className = 'kontakt-okno';
    okno.setAttribute('aria-labelledby', 'kontakt-okno-tytul');
    okno.innerHTML =
      '<button type="button" class="kontakt-okno-x" aria-label="' + T.close + '">×</button>' +
      '<h2 id="kontakt-okno-tytul"></h2><p class="kontakt-okno-info"></p>' +
      '<p class="kontakt-okno-wartosc"></p>' +
      '<div class="kontakt-okno-przyciski"><a class="btn primary kontakt-okno-idz" data-bez-okna></a>' +
      '<button type="button" class="btn secondary kontakt-okno-kopiuj"></button></div>' +
      '<p class="kontakt-okno-status" aria-live="polite"></p>';
    document.body.append(okno);
    okno.querySelector('.kontakt-okno-x').addEventListener('click', () => okno.close());
    okno.addEventListener('click', e => { if (e.target === okno) okno.close(); });
    okno.querySelector('.kontakt-okno-kopiuj').addEventListener('click', async () => {
      const v = okno.querySelector('.kontakt-okno-wartosc').textContent, s = okno.querySelector('.kontakt-okno-status');
      try { await navigator.clipboard.writeText(v); s.textContent = T.copied; }
      catch {
        const r = document.createRange(); r.selectNodeContents(okno.querySelector('.kontakt-okno-wartosc'));
        const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r);
        try { document.execCommand('copy'); s.textContent = T.copied; } catch { s.textContent = ''; }
      }
    });
  }
  function pokaz(href) {
    if (!okno) zbuduj();
    const tel = href.startsWith('tel:');
    const d = window.MAGIK_DANE || {};
    const wartosc = String((tel ? d.telefon : d.email) || href.replace(/^(tel|mailto):/, '')).trim();
    okno.querySelector('h2').textContent = tel ? T.tel : T.mail;
    okno.querySelector('.kontakt-okno-info').textContent = tel ? T.telInfo : T.mailInfo;
    okno.querySelector('.kontakt-okno-wartosc').textContent = wartosc;
    const idz = okno.querySelector('.kontakt-okno-idz');
    idz.href = href; idz.textContent = tel ? T.telGo : T.mailGo;
    okno.querySelector('.kontakt-okno-kopiuj').textContent = T.copy;
    okno.querySelector('.kontakt-okno-status').textContent = '';
    okno.showModal();
    idz.focus();
  }
  document.addEventListener('click', e => {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest && e.target.closest('a[href^="tel:"],a[href^="mailto:"]');
    if (!a || a.hasAttribute('data-bez-okna')) return;
    e.preventDefault();
    pokaz(a.getAttribute('href'));
  });
})();
