/*
 * FORMULARZ ZAPISU (landing1 i inne strony z formularzem .lead-form)
 * -------------------------------------------------------------------
 * USTAWIENIA.tryb:
 *   'test'       – nic nie jest wysyłane, formularz tylko pokazuje podziękowanie (domyślnie).
 *   'mailerlite' – kontakt trafia na listę w MailerLite. Wpisz numer konta i formularza
 *                  z kodu „embedded form” (adres .../jsonp/KONTO/forms/FORMULARZ/subscribe).
 *                  Pola w MailerLite: name, last_name, email, phone.
 *   'web3forms'  – zgłoszenie przychodzi mailem; wpisz klucz w USTAWIENIA.klucz.
 *   'adres'      – wysyła JSON (POST) na adres z USTAWIENIA.adres.
 *
 * WERSJA DLA LANDINGU (narzedzia/landing-zrodlo/formularz.js, kopiowana do landing/assets/js/):
 *   - formularz może sam podać tryb i adres: data-tryb="adres" data-adres="kontakt.php",
 *   - data-dziekuje="dziekuje.html" = po wysłaniu przejście na stronę z podziękowaniem
 *     (dzięki temu wysłane formularze widać w statystykach serwera jako odsłony tej strony),
 *   - e-mail jest sprawdzany tylko wtedy, gdy jest wymagany albo wpisany,
 *   - poza prawdziwym serwerem (podgląd, plik na dysku) formularz działa w trybie testowym.
 */
const USTAWIENIA = {
  tryb: 'test',
  mailerlite: {konto: '', formularz: ''},
  klucz: '',
  adres: ''
};

(() => {
  'use strict';
  const form = document.getElementById('lead-form');
  if (!form) return;
  const lang = (document.documentElement.lang || 'pl').slice(0, 2);
  const T = {
    pl: {imie: 'Wpisz imię.', poznanie: 'Zaznacz, gdzie się poznaliśmy.', ubezpieczenie: 'Wpisz, jakie ubezpieczenie chcesz kupić.', nazwisko: 'Wpisz nazwisko.', telefon: 'Wpisz numer telefonu (min. 9 cyfr).', email: 'Wpisz poprawny adres e-mail.',
         zgoda: 'Zaznacz wymaganą zgodę.', telZgoda: 'Wpisz numer telefonu, jeśli mam zadzwonić.', wysylam: 'Wysyłam…',
         ok: 'Dziękuję! Mam Twój kontakt.', test: 'Tryb testowy: nic nie zostało wysłane.', blad: 'Nie udało się wysłać. Spróbuj jeszcze raz.'},
    en: {imie: 'Please enter your first name.', poznanie: 'Please choose where we met.', ubezpieczenie: 'Please enter what insurance you want to buy.', nazwisko: 'Please enter your last name.', telefon: 'Please enter a phone number (at least 9 digits).', email: 'Please enter a valid email address.',
         zgoda: 'Please tick the required consent.', telZgoda: 'Please enter your phone number if you want a call.', wysylam: 'Sending…',
         ok: 'Thank you! I have your details.', test: 'Test mode: nothing was sent.', blad: 'Sending failed. Please try again.'},
    de: {imie: 'Bitte geben Sie Ihren Vornamen ein.', poznanie: 'Bitte wählen Sie, wo wir uns kennengelernt haben.', ubezpieczenie: 'Bitte geben Sie an, welche Versicherung Sie möchten.', nazwisko: 'Bitte geben Sie Ihren Nachnamen ein.', telefon: 'Bitte geben Sie eine Telefonnummer ein (mind. 9 Ziffern).', email: 'Bitte geben Sie eine gültige E-Mail-Adresse ein.',
         zgoda: 'Bitte bestätigen Sie die erforderliche Einwilligung.', telZgoda: 'Bitte geben Sie Ihre Telefonnummer ein, wenn ich anrufen soll.', wysylam: 'Wird gesendet…',
         ok: 'Vielen Dank! Ich habe Ihre Daten.', test: 'Testmodus: Es wurde nichts gesendet.', blad: 'Senden fehlgeschlagen. Bitte erneut versuchen.'}
  }[lang] || null;
  if (!T) return;
  const status = document.getElementById('lead-status');
  const pole = n => form.elements[n];
  const okTekst = form.dataset.ok || T.ok;
  const podglad = location.protocol === 'file:' || /(^|\.)claude(usercontent)?\.(ai|site|com)$|localhost|127\.0\.0\.1/.test(location.hostname);
  const tryb = podglad ? 'test' : (form.dataset.tryb || USTAWIENIA.tryb);
  const adres = form.dataset.adres || USTAWIENIA.adres;

  function sprawdz() {
    const bledy = [];
    const oznacz = (el, zle, tekst) => { el.setAttribute('aria-invalid', zle ? 'true' : 'false'); if (zle) bledy.push([el, tekst]); };
    const aktywne = n => (pole(n) && !pole(n).disabled ? pole(n) : null);
    const imie = aktywne('imie'), nazwisko = aktywne('nazwisko'), mail = aktywne('email'), tel = aktywne('telefon'), telZgoda = aktywne('zgoda_telefon');
    if (imie) oznacz(imie, imie.required && !imie.value.trim(), T.imie);
    if (nazwisko) oznacz(nazwisko, nazwisko.required && !nazwisko.value.trim(), T.nazwisko);
    const poznanie = form.querySelectorAll('input[name=poznanie]'), ubezp = aktywne('ubezpieczenie');
    if (poznanie.length && ![...poznanie].some(r => r.checked)) bledy.push([poznanie[0], T.poznanie]);
    if (ubezp) oznacz(ubezp, ubezp.required && !ubezp.value.trim(), T.ubezpieczenie);
    if (tel) {
      const cyfry = tel.value.replace(/[^\d]/g, '');
      const potrzebny = tel.required || (telZgoda && telZgoda.checked);
      oznacz(tel, (potrzebny || cyfry) && cyfry.length < 9, !tel.required && !cyfry ? T.telZgoda : T.telefon);
    }
    if (mail) oznacz(mail, (mail.required || mail.value.trim()) && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail.value.trim()), T.email);
    for (const box of form.querySelectorAll('input[type=checkbox][required]:not(:disabled)')) if (!box.checked) bledy.push([box, T.zgoda]);
    return bledy;
  }

  async function wyslij(dane) {
    const ml = USTAWIENIA.mailerlite;
    if (tryb === 'mailerlite' && ml.konto && ml.formularz) {
      const fd = new FormData();
      fd.append('fields[name]', dane.imie || ''); fd.append('fields[last_name]', dane.nazwisko || ''); fd.append('fields[email]', dane.email);
      if (dane.telefon) fd.append('fields[phone]', dane.telefon);
      fd.append('ml-submit', '1'); fd.append('anticsrf', 'true');
      const url = 'https://assets.mailerlite.com/jsonp/' + encodeURIComponent(ml.konto) + '/forms/' + encodeURIComponent(ml.formularz) + '/subscribe';
      try {
        const r = await fetch(url, {method: 'POST', body: fd});
        const j = await r.json().catch(() => ({}));
        if (!r.ok || j.success === false) throw new Error('mailerlite ' + r.status);
      } catch (err) {
        if (!(err instanceof TypeError)) throw err;
        await fetch(url, {method: 'POST', body: fd, mode: 'no-cors'}); // gdy przeglądarka nie pokaże odpowiedzi
      }
      return 'ok';
    }
    if (tryb === 'web3forms' && USTAWIENIA.klucz) {
      const r = await fetch('https://api.web3forms.com/submit', {method: 'POST', headers: {'Content-Type': 'application/json', Accept: 'application/json'},
        body: JSON.stringify({access_key: USTAWIENIA.klucz, subject: 'Nowy kontakt ze strony: ' + (dane.imie || dane.email), from_name: 'magikprzezz.pl', ...dane})});
      if (!r.ok) throw new Error('web3forms ' + r.status);
      return 'ok';
    }
    if (tryb === 'adres' && adres) {
      const r = await fetch(adres, {method: 'POST', headers: {'Content-Type': 'application/json', Accept: 'application/json'}, body: JSON.stringify(dane)});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error('adres ' + r.status);
      return 'ok';
    }
    await new Promise(r => setTimeout(r, 500));
    return 'test';
  }

  form.addEventListener('submit', async e => {
    e.preventDefault();
    status.className = 'lead-status';
    if (pole('www') && pole('www').value) { status.textContent = okTekst; form.reset(); return; } // pułapka na boty
    const bledy = sprawdz();
    if (bledy.length) { status.textContent = bledy[0][1]; status.classList.add('lead-blad'); bledy[0][0].focus(); return; }
    const dane = {jezyk: lang, strona: location.pathname, czas: new Date().toISOString()};
    for (const el of form.elements) {
      if (!el.name || el.name === 'www' || el.disabled) continue;
      if (el.type === 'radio') { if (el.checked) dane[el.name] = el.value; continue; }
      dane[el.name] = el.type === 'checkbox' ? (el.checked ? 'tak' : 'nie') : el.value.trim();
    }
    const przycisk = form.querySelector('.lead-wyslij');
    przycisk.disabled = true; status.textContent = T.wysylam;
    try {
      const wynik = await wyslij(dane);
      form.reset();
      if (wynik === 'ok' && form.dataset.dziekuje) { location.href = form.dataset.dziekuje; return; }
      status.textContent = okTekst + (wynik === 'test' ? ' (' + T.test + ')' : '');
      status.classList.add('lead-ok');
    } catch (err) {
      status.textContent = T.blad; status.classList.add('lead-blad');
    } finally { przycisk.disabled = false; }
  });
})();
