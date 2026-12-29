{
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // theme
  const themeBtn = document.getElementById('theme');
  const setIcon = () => { if (themeBtn) themeBtn.textContent = root.dataset.theme === 'light' ? '☾' : '☀'; };
  setIcon();
  themeBtn?.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('theme', root.dataset.theme); } catch (e) {}
    setIcon();
  });

  // mobile menu
  const menuBtn = document.getElementById('menu');
  const links = document.getElementById('links');
  menuBtn?.addEventListener('click', () => links.classList.toggle('open'));

  // active nav link
  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.links a').forEach(a => {
    const href = a.getAttribute('href');
    if (href === page || (page.startsWith('neural') && href === 'projects.html')) a.classList.add('on');
  });

  // project filter
  const filterBtns = document.querySelectorAll('.filters button');
  filterBtns.forEach(b => b.addEventListener('click', () => {
    filterBtns.forEach(x => x.classList.toggle('on', x === b));
    const f = b.dataset.f;
    document.querySelectorAll('.grid .card').forEach(c => {
      c.style.display = (f === 'all' || c.dataset.cat === f) ? '' : 'none';
    });
  }));

  // scroll reveal
  const items = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    items.forEach(el => el.classList.add('in'));
  } else {
    const io = new IntersectionObserver(entries => entries.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { threshold: 0.12 });
    items.forEach((el, i) => { el.style.transitionDelay = (i % 4) * 80 + 'ms'; io.observe(el); });
    setTimeout(() => items.forEach(el => el.classList.add('in')), 2500);
  }

  // count-up stats
  const counters = document.querySelectorAll('[data-count]');
  const runCount = el => {
    const end = parseFloat(el.dataset.count), suf = el.dataset.suffix || '';
    if (reduce) { el.textContent = end + suf; return; }
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const p = Math.min((t - t0) / dur, 1), v = end * (1 - Math.pow(1 - p, 3));
      el.textContent = (end % 1 ? v.toFixed(1) : Math.round(v)) + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if ('IntersectionObserver' in window) {
    const co = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { runCount(e.target); co.unobserve(e.target); }
    }), { threshold: 0.5 });
    counters.forEach(c => co.observe(c));
  } else counters.forEach(runCount);

  // typing terminal
  const term = document.getElementById('term');
  if (term) {
    const lines = [
      ['$ ', 'dim', 'flash --target stm32n6 rugged_voice.elf'],
      ['', 'ok', '[ok] board up · Cortex-M55 @ 800 MHz · NPU online'],
      ['', 'ok', '[ok] freertos: 5 tasks scheduled'],
      ['', 'ok', '[ok] dma: double buffer armed, 0 underruns'],
      ['', 'warn', '[trace] buffer-swap race fixed, soak test passed'],
      ['$ ', 'dim', 'say "hello, recruiter"'],
      ['', 'ok', '[npu] synthesizing speech... done'],
    ];
    const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    if (reduce) {
      term.innerHTML = lines.map(([p, c, t]) => `<span class="dim">${p}</span><span class="${c}">${esc(t)}</span>`).join('\n');
    } else {
      let li = 0, ci = 0, html = '';
      const tick = () => {
        if (li >= lines.length) { term.innerHTML = html + '<span class="cursor"></span>'; return; }
        const [p, c, t] = lines[li];
        if (ci === 0) html += `<span class="dim">${p}</span><span class="${c}">`;
        if (ci < t.length) {
          html += esc(t[ci]); ci++;
          term.innerHTML = html + '</span><span class="cursor"></span>';
          setTimeout(tick, p ? 38 : 12);
        } else {
          html += '</span>\n'; li++; ci = 0;
          setTimeout(tick, 380);
        }
      };
      setTimeout(tick, 600);
    }
  }

  // copy email
  document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', e => {
    e.preventDefault();
    navigator.clipboard?.writeText(b.dataset.copy).then(() => {
      b.textContent = 'Copied'; setTimeout(() => (b.textContent = 'Copy'), 1600);
    }).catch(() => {});
  }));

  // remove logo images that fail to load (monogram shows instead)
  document.querySelectorAll('.logo img').forEach(img => {
    const drop = () => img.remove();
    if (img.complete && !img.naturalWidth) drop(); else img.addEventListener('error', drop);
  });

  const y = document.getElementById('y');
  if (y) y.textContent = new Date().getFullYear();
}
