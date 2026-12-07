/* Motyw jasny/ciemny. Bez zapisanego wyboru strona idzie za ustawieniem systemu. */
(() => {
  const key = 'magik-color-theme';
  const root = document.documentElement;
  const system = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;
  let saved = null;
  try {
    const value = localStorage.getItem(key);
    if (value === 'light' || value === 'dark') saved = value;
  } catch {}
  const current = () => saved || (system && system.matches ? 'light' : 'dark');
  const apply = () => {
    const mode = current();
    const dark = mode === 'dark';
    root.dataset.theme = mode;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = dark ? '#050506' : '#f2f4f5';
    const button = document.querySelector('[data-theme-toggle]');
    if (!button) return;
    button.setAttribute('aria-pressed', String(dark));
    button.querySelector('span').textContent = dark ? 'Ciemny' : 'Jasny';
  };
  apply();
  if (system && system.addEventListener) system.addEventListener('change', () => { if (!saved) apply(); });
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('[data-theme-toggle]');
    if (!button) return;
    apply();
    button.hidden = false;
    button.addEventListener('click', () => {
      saved = current() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, saved); } catch {}
      apply();
    });
  });
})();
