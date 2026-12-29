/* Landing: różdżka obok zdania „Najpierw zrozum…” obraca się przy przewijaniu (Marcel 2026-12-29). */
(() => {
  const img = document.querySelector('.lp-rozdzka');
  if (!img || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const sekcja = img.closest('.manifest') || img;
  let czeka = false;
  const obroc = () => {
    czeka = false;
    const r = sekcja.getBoundingClientRect(), h = innerHeight;
    // 0, gdy sekcja wchodzi od dołu ekranu; 1, gdy wychodzi górą.
    const p = Math.min(1, Math.max(0, (h - r.top) / (h + r.height)));
    img.style.transform = `rotate(${(p * 360 - 180).toFixed(1)}deg)`;
  };
  addEventListener('scroll', () => { if (!czeka) { czeka = true; requestAnimationFrame(obroc); } }, {passive: true});
  addEventListener('resize', obroc);
  obroc();
})();
