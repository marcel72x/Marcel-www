/* Efekty przewijania: wjazd sekcji z rozmycia, liczniki, zdanie zapalane słowo po słowie,
   napis w stopce litera po literze. Bez JS (albo przy ograniczeniu ruchu) wszystko jest widoczne od razu. */
(() => {
  'use strict';
  const root = document.documentElement;
  const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window)) return;

  // Zdanie manifestu: każde słowo w osobnym <span>.
  const text = document.querySelector('.manifest-text');
  if (text) {
    text.innerHTML = text.textContent.trim().split(/\s+/).map(w => '<span class="w">' + w + '</span>').join(' ');
  }
  // Napis w stopce: każda litera w osobnym <span>.
  const mark = document.querySelector('.wordmark');
  if (mark) {
    mark.innerHTML = [...mark.textContent].map((c, i) =>
      c === ' ' ? ' ' : '<span class="l" style="--i:' + i + '">' + c + '</span>').join('');
  }

  root.classList.add('fx');

  const count = el => {
    const end = Number(el.dataset.licz) || 0;
    if (calm) { el.textContent = end; return; }
    const start = performance.now(), time = 1400;
    const step = now => {
      const t = Math.min(1, (now - start) / time);
      el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(step);
    };
    el.textContent = '0';
    requestAnimationFrame(step);
  };

  const seen = new IntersectionObserver(entries => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      e.target.classList.add('on');
      e.target.querySelectorAll('[data-licz]').forEach(count);
      seen.unobserve(e.target);
    }
  }, { threshold: 0.18, rootMargin: '0px 0px -6% 0px' });
  document.querySelectorAll('.reveal, .stat, .wordmark').forEach(el => seen.observe(el));

  // Manifest: jasność słów zależy od tego, jak daleko przewinięto sekcję.
  const section = document.querySelector('.manifest');
  if (section && text && !calm) {
    const words = [...text.querySelectorAll('.w')];
    let queued = false;
    const paint = () => {
      queued = false;
      const box = section.getBoundingClientRect();
      const range = Math.max(1, box.height - window.innerHeight);
      const p = Math.min(1, Math.max(0, -box.top / range)) * 1.15;
      words.forEach((w, i) => {
        const local = Math.min(1, Math.max(0, p * words.length - i));
        w.style.setProperty('--o', (0.16 + 0.84 * local).toFixed(2));
      });
    };
    const onScroll = () => { if (!queued) { queued = true; requestAnimationFrame(paint); } };
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    paint();
  }
})();
