/*
 * LANDING /poradnik: warianty A/B i formularze
 * --------------------------------------------
 * Wariant A: poradnik pobiera się od razu, zapis na newsletter jest opcjonalny.
 * Wariant B: link do poradnika przychodzi e-mailem, zgoda na newsletter jest osobna i opcjonalna.
 *
 * Który wariant widzi gość:
 *   - adres z ?wariant=a lub ?wariant=b (albo #wariant-a / #wariant-b) wymusza wariant,
 *   - testAB: false (decyzja Marcela z 20.12.2026) → każdy widzi wariant B,
 *   - testAB: true → strona losuje 50/50 i zapamiętuje wynik w przeglądarce gościa.
 *
 * TRYB TESTOWY: dopóki testowy jest true, formularze NICZEGO nie wysyłają.
 * Podłączenie MailerLite zrobimy dopiero po założeniu konta i uzupełnieniu
 * informacji o prywatności.
 */
window.MAGIK_PORADNIK = {
  testowy: true,
  testAB: false,          // true = losowanie A/B; false = wszyscy widzą domyslnyWariant
  domyslnyWariant: 'b'
};

(() => {
  'use strict';
  const cfg = window.MAGIK_PORADNIK;
  const KEY = 'magik-poradnik-wariant';
  const root = document.documentElement;

  function wariantZAdresu() {
    const q = new URLSearchParams(location.search).get('wariant');
    if (q === 'a' || q === 'b') return q;
    const h = location.hash.match(/^#wariant-(a|b)$/);
    if (h) return h[1];
    const forced = root.dataset.wariant;
    return forced === 'a' || forced === 'b' ? forced : null;
  }

  function wybierzWariant() {
    const z = wariantZAdresu();
    if (z) return z;
    if (!cfg.testAB) return cfg.domyslnyWariant === 'a' ? 'a' : 'b';
    try {
      const saved = localStorage.getItem(KEY);
      if (saved === 'a' || saved === 'b') return saved;
      const los = Math.random() < 0.5 ? 'a' : 'b';
      localStorage.setItem(KEY, los);
      return los;
    } catch { return Math.random() < 0.5 ? 'a' : 'b'; }
  }

  function pokaz(w) {
    root.dataset.wariantAktywny = w;
    for (const el of document.querySelectorAll('[data-wariant-blok]')) el.hidden = el.dataset.wariantBlok !== w;
    for (const el of document.querySelectorAll('[data-nazwa-wariantu]')) {
      el.textContent = w === 'a' ? 'wariant A (poradnik od razu)' : 'wariant B (poradnik na e-mail)';
    }
    for (const b of document.querySelectorAll('[data-pokaz-wariant]')) b.setAttribute('aria-pressed', String(b.dataset.pokazWariant === w));
  }

  const emailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);

  function obsluzFormularz(form) {
    const blad = form.querySelector('[data-blad]');
    const sukces = form.querySelector('[data-sukces]');
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const email = form.elements.email.value.trim();
      const zgoda = form.elements.zgoda_newsletter;
      let msg = '';
      if (!emailOk(email)) msg = 'Wpisz poprawny adres e-mail, np. jan@przyklad.pl.';
      else if (zgoda && zgoda.required && !zgoda.checked) msg = 'Zaznacz zgodę na newsletter, żeby się zapisać.';
      blad.textContent = msg;
      blad.hidden = !msg;
      if (msg) { (msg.startsWith('Wpisz') ? form.elements.email : zgoda).focus(); return; }

      // Tu w przyszłości wyślemy dane do MailerLite. Teraz (tryb testowy) nic nie wychodzi ze strony.
      if (!cfg.testowy) return;

      for (const el of form.querySelectorAll('[data-email-echo]')) el.textContent = email;
      for (const el of form.querySelectorAll('[data-gdy-newsletter]')) el.hidden = !(zgoda && zgoda.checked);
      for (const el of form.querySelectorAll('label, button[type=submit], .lp-privacy, .lp-form-lead, .lp-form-title')) el.hidden = true;
      sukces.hidden = false;
      sukces.focus();
    });
  }

  function init() {
    const w = wybierzWariant();
    pokaz(w);
    for (const el of document.querySelectorAll('[data-tryb-testowy]')) el.hidden = !cfg.testowy;
    for (const b of document.querySelectorAll('[data-pokaz-wariant]')) b.addEventListener('click', () => pokaz(b.dataset.pokazWariant));
    for (const f of document.querySelectorAll('[data-formularz]')) obsluzFormularz(f);
    for (const a of document.querySelectorAll('.lp-download')) {
      a.addEventListener('click', () => {
        const s = a.parentElement.querySelector('[data-status-pobrania]');
        if (s) s.hidden = false;
      });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
