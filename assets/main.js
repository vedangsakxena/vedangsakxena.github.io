{
  const root = document.documentElement;
  const saved = (() => { try { return localStorage.getItem('theme'); } catch (e) { return null; } })();
  if (saved) root.dataset.theme = saved;

  const themeBtn = document.getElementById('theme');
  const setIcon = () => { if (themeBtn) themeBtn.textContent = root.dataset.theme === 'light' ? '☾' : '☀'; };
  setIcon();
  themeBtn?.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
    setIcon();
  });

  const menuBtn = document.getElementById('menu');
  const links = document.getElementById('links');
  menuBtn?.addEventListener('click', () => links.classList.toggle('open'));

  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.links a').forEach(a => {
    const href = a.getAttribute('href').split('/').pop();
    if (href === page || (page.startsWith('neural') && href === 'projects.html')) a.classList.add('on');
  });

  const filterBtns = document.querySelectorAll('.filters button');
  filterBtns.forEach(b => b.addEventListener('click', () => {
    filterBtns.forEach(x => x.classList.toggle('on', x === b));
    const f = b.dataset.f;
    document.querySelectorAll('.grid .card').forEach(c => {
      c.style.display = (f === 'all' || c.dataset.cat === f) ? '' : 'none';
    });
  }));

  const y = document.getElementById('y');
  if (y) y.textContent = new Date().getFullYear();
}
