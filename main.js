/* LENTZ · Apresentação comercial — comportamento */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* ---------- progresso + navbar + parallax ---------- */
  const bar = $('#progress'), nav = $('#nav');
  const mocks = $$('.mock');
  function parallax() {
    mocks.forEach(m => {
      const r = m.parentElement.getBoundingClientRect();
      if (r.bottom < -200 || r.top > innerHeight + 200) return;
      const t = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
      m.style.setProperty('--py', Math.max(-1, Math.min(1, t)) * -14 + 'px');
    });
  }
  /* linhas animadas pela rolagem (fluxo e implantação) */
  const lines = [['flowLine', $('#como-funciona')], ['tlLine', $('#implantacao')]];
  function scrub() {
    lines.forEach(([id, sec]) => {
      const el = document.getElementById(id); if (!el || !sec) return;
      const r = sec.getBoundingClientRect();
      const p = reduce ? 1 : Math.max(0, Math.min(1, (innerHeight * .85 - r.top) / (innerHeight * .75)));
      el.style.setProperty('--p', p);
      el.parentElement.style.setProperty('--p', p);
    });
  }
  const onScroll = () => {
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.width = (h > 0 ? (scrollY / h) * 100 : 0) + '%';
    nav.classList.toggle('solid', scrollY > 40);
    scrub();
    if (!reduce) parallax();
  };

  /* ---------- entrada das seções ---------- */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .12, rootMargin: '0px 0px -5% 0px' });
  $$('.reveal').forEach(el => reduce ? el.classList.add('in') : io.observe(el));

  /* ---------- vídeos: carrega perto da tela, toca só quando visível ---------- */
  const vids = $$('video[data-src]');
  const loadIO = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting && !v.src) { v.src = v.dataset.src; v.load(); }
  }), { rootMargin: '1200px 0px' });
  const playIO = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (reduce) return;
    if (e.isIntersecting) { v.play().catch(() => {}); } else { v.pause(); }
  }), { threshold: .35 });
  vids.forEach(v => { loadIO.observe(v); playIO.observe(v); if (reduce) v.controls = true; });

  /* ---------- simulador de economia de diesel ---------- */
  const f = id => document.getElementById(id);
  const fmtInt = n => Math.round(n).toLocaleString('pt-BR');
  const cur = { l: 0, m: 0, y: 0 };
  function sim(animate) {
    const trucks = +f('s-trucks').value || 0, km = +f('s-km').value || 0;
    const avg = +f('s-avg').value || 0, price = +f('s-price').value || 0, gain = +f('s-gain').value || 0;
    f('s-gain-out').textContent = gain.toFixed(2).replace('.', ',') + ' km/L';
    const total = trucks * km;
    const liters = avg > 0 ? total * (1 / avg - 1 / (avg + gain)) : 0;
    const month = liters * price, year = month * 12;
    const to = { l: liters, m: month, y: year };
    const draw = v => {
      f('r-liters').textContent = fmtInt(v.l) + ' L';
      f('r-month').textContent = 'R$ ' + fmtInt(v.m);
      f('r-year').textContent = 'R$ ' + fmtInt(v.y);
    };
    if (reduce || !animate) { Object.assign(cur, to); draw(to); return; }
    const from = { ...cur }, t0 = performance.now(), dur = 450;
    const tick = now => {
      const p = Math.min(1, (now - t0) / dur), k = 1 - Math.pow(1 - p, 3);
      const v = { l: from.l + (to.l - from.l) * k, m: from.m + (to.m - from.m) * k, y: from.y + (to.y - from.y) * k };
      draw(v); Object.assign(cur, v);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }
  $$('#sim input').forEach(i => i.addEventListener('input', () => sim(true)));
  sim(false);
  /* conta de 0 até o valor ao entrar na tela */
  const simIO = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { simIO.disconnect(); if (!reduce) { Object.assign(cur, { l: 0, m: 0, y: 0 }); sim(true); } }
  }), { threshold: .4 });
  if ($('.sim__result')) simIO.observe($('.sim__result'));

  /* ---------- chat simulado (perguntas digitadas) ---------- */
  const qs = ['Resumo do mês', 'Caminhões com custo por km acima da meta', 'Quais lançamentos estão sem placa?', 'Quanto a frota gastou de diesel este mês?'];
  const typed = f('chatTyped'), log = f('chatLog');
  if (typed && !reduce) {
    let qi = 0, alive = false;
    const wait = ms => new Promise(r => setTimeout(r, ms));
    async function loop() {
      while (alive) {
        const q = qs[qi % qs.length]; typed.textContent = '';
        for (const ch of q) { if (!alive) return; typed.textContent += ch; await wait(38); }
        await wait(500); if (!alive) return;
        typed.textContent = '';
        log.innerHTML = '';
        const u = document.createElement('div'); u.className = 'msg msg--u'; u.textContent = q; log.appendChild(u);
        await wait(600); if (!alive) return;
        const a = document.createElement('div'); a.className = 'msg msg--a'; a.innerHTML = 'Consultando os números da sua frota <em>…</em>'; log.appendChild(a);
        await wait(2400); qi++;
      }
    }
    new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting && !alive) { alive = true; loop(); }
      else if (!e.isIntersecting) { alive = false; }
    }), { threshold: .3 }).observe(f('chat'));
  }

  /* ---------- FAQ: abre tudo na impressão ---------- */
  addEventListener('beforeprint', () => $$('details').forEach(d => d.setAttribute('open', '')));

  /* ---------- navegação como slides ---------- */
  const slides = () => $$('.slide');
  const go = dir => {
    const list = slides();
    const cur = list.findIndex(s => s.getBoundingClientRect().bottom > innerHeight * .45);
    const next = Math.max(0, Math.min(list.length - 1, (cur < 0 ? 0 : cur) + dir));
    list[next].scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  };
  addEventListener('keydown', e => {
    if (e.target.closest('input,textarea,select,summary')) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.key === 'ArrowRight' || (e.key === ' ' && !e.shiftKey)) { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft' || (e.key === ' ' && e.shiftKey)) { e.preventDefault(); go(-1); }
    else if (e.key === 'p' || e.key === 'P') document.documentElement.classList.toggle('present');
  });

  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
})();
