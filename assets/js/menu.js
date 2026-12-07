(() => {
  const menu = document.querySelector('.mobile-nav');
  if (!menu) return;
  for (const link of menu.querySelectorAll('a')) link.addEventListener('click', () => { menu.open = false; });
  menu.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape' || !menu.open) return;
    menu.open = false;
    menu.querySelector('summary').focus();
  });
})();
