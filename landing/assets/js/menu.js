(() => {
  const menu = document.querySelector('.mobile-nav');
  if (menu) {
    for (const link of menu.querySelectorAll('a')) link.addEventListener('click', () => { menu.open = false; });
    menu.addEventListener('keydown', (event) => {
      if (event.key !== 'Escape' || !menu.open) return;
      menu.open = false;
      menu.querySelector('summary').focus();
    });
  }

  // Kliknięcie w link do sekcji: sekcja staje na środku ekranu (a wysoka sekcja tuż pod paskiem u góry).
  const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.addEventListener('click', (event) => {
    const link = event.target.closest('a[href^="#"]');
    if (!link || link.classList.contains('skip') || event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey) return;
    const id = decodeURIComponent(link.getAttribute('href').slice(1));
    const target = id === 'gora' ? document.body : document.getElementById(id);
    if (!target) return;
    event.preventDefault();
    let top = 0;
    if (target !== document.body) {
      const bar = document.querySelector('.top');
      const barH = bar ? bar.getBoundingClientRect().height : 0;
      const box = target.getBoundingClientRect();
      const room = window.innerHeight - barH;
      const start = window.scrollY + box.top;
      top = box.height < room ? start - barH - (room - box.height) / 2 : start - barH - 16;
    }
    window.scrollTo({ top: Math.max(0, top), behavior: calm ? 'auto' : 'smooth' });
    try { history.replaceState(null, '', '#' + id); } catch {}
    if (id === 'gora') return;
    target.setAttribute('tabindex', '-1');
    target.focus({ preventScroll: true });
  });
})();
