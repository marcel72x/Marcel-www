/* Motyw jasny/ciemny. Bez zapisanego wyboru strona idzie za ustawieniem systemu
   (albo za motywem, który narzuca okno podglądu). Wybór kliknięty przez gościa zawsze wygrywa. */
(() => {
  const key = 'magik-color-theme';
  const root = document.documentElement;
  const system = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;
  let saved = null;
  let outside = null;
  let mine = null;
  let fixes = 0;
  try {
    const value = localStorage.getItem(key);
    if (value === 'light' || value === 'dark') saved = value;
  } catch {}
  const current = () => saved || outside || (system && system.matches ? 'light' : 'dark');
  const apply = () => {
    const mode = current();
    const dark = mode === 'dark';
    mine = mode;
    root.dataset.theme = mode;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = dark ? '#050506' : '#fbfbfa';
    const button = document.querySelector('[data-theme-toggle]');
    if (!button) return;
    const lang = (root.lang || 'pl').slice(0, 2);
    // Przycisk pokazuje tryb, na który się przełączysz (na ciemnej stronie: „Jasny”).
    const names = { pl: ['Ciemny', 'Jasny', 'Włącz tryb '], en: ['Dark', 'Light', 'Switch to mode: '], de: ['Dunkel', 'Hell', 'Modus wechseln: '] }[lang] || ['Ciemny', 'Jasny', 'Włącz tryb '];
    const next = dark ? names[1] : names[0];
    button.querySelector('span').textContent = next;
    button.setAttribute('aria-label', names[2] + next.toLowerCase());
  };
  apply();
  // Ktoś z zewnątrz (np. okno podglądu) zmienił motyw strony: przywróć wybór gościa albo przyjmij nowy motyw.
  const watch = new MutationObserver(() => {
    const value = root.dataset.theme;
    if (value === mine || fixes > 50) return;
    fixes++;
    if (!saved && (value === 'light' || value === 'dark')) outside = value;
    apply();
  });
  watch.observe(root, { attributes: true, attributeFilter: ['data-theme'] });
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
