/* Landing: odwracane kafelki obszarów i mini-quiz „czy polisa wypłaci?” */
(() => {
  'use strict';
  for (const kafel of document.querySelectorAll('.lp-obszar')) {
    kafel.addEventListener('click', () => kafel.setAttribute('aria-expanded', kafel.getAttribute('aria-expanded') === 'true' ? 'false' : 'true'));
  }
  const pytania = [...document.querySelectorAll('.lp-quiz-pyt')];
  const podsumowanie = document.getElementById('lp-quiz-podsumowanie');
  let dobre = 0, odpowiedziane = 0;
  for (const p of pytania) {
    p.querySelectorAll('[data-odp]').forEach(b => b.addEventListener('click', () => {
      if (p.classList.contains('odpowiedziane')) return;
      p.classList.add('odpowiedziane');
      const ok = b.dataset.odp === p.dataset.dobra;
      if (ok) dobre++;
      odpowiedziane++;
      b.classList.add(ok ? 'trafione' : 'chybione');
      p.querySelectorAll('[data-odp]').forEach(x => { x.disabled = true; x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      const w = p.querySelector('.lp-quiz-wynik');
      w.textContent = ok ? 'Dobrze!' : 'Niestety nie.';
      w.className = 'lp-quiz-wynik ' + (ok ? 'trafione' : 'chybione');
      w.hidden = false;
      p.querySelector('.lp-quiz-wyjasnienie').hidden = false;
      if (podsumowanie && odpowiedziane === pytania.length) {
        podsumowanie.textContent = 'Twój wynik: ' + dobre + ' z ' + pytania.length + '. To tylko 4 z 12 pułapek. Wszystkie opisuję w bezpłatnym poradniku na dole strony.';
        podsumowanie.classList.add('gotowe');
      }
    }));
  }
})();
