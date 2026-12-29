/* Landing: różdżka obok zdania „Najpierw zrozum…” rysuje się przy przewijaniu,
   od ogonka po łuku do gwiazdy i dalej smugą, a potem zostaje jako logo (Marcel 2026-12-29). */
(() => {
  const img = document.querySelector('.lp-rozdzka');
  if (!img) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { img.style.setProperty('--k', '370deg'); return; }
  const sekcja = img.closest('.manifest') || img;
  let czeka = false;
  const rysuj = () => {
    czeka = false;
    const r = sekcja.getBoundingClientRect(), h = innerHeight;
    // 0, gdy sekcja wchodzi od dołu; 1, gdy jej środek dochodzi do środka ekranu. Dalej stoi.
    const p = Math.min(1, Math.max(0, (h - r.top) / (h / 2 + r.height / 2)));
    img.style.setProperty('--k', (p * 370).toFixed(1) + 'deg');
  };
  addEventListener('scroll', () => { if (!czeka) { czeka = true; requestAnimationFrame(rysuj); } }, {passive: true});
  addEventListener('resize', rysuj);
  rysuj();
})();
