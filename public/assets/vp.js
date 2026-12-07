(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  const fine = window.matchMedia('(hover: hover) and (pointer: fine)');
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  /* ------------------------------------------------------------------
     Kopfzeile: Schatten nach dem Scrollen, Menü am Handy, aktiver Abschnitt
  ------------------------------------------------------------------ */
  const hdr = $('#hdr');
  const burger = $('#burger');
  const onScroll = () => hdr.classList.toggle('is-stuck', window.scrollY > 8);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const setMenu = (open) => {
    hdr.classList.toggle('is-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Menü schliessen' : 'Menü öffnen');
    $('use', burger).setAttribute('href', open ? '#i-close' : '#i-menu');
  };
  burger.addEventListener('click', () => setMenu(!hdr.classList.contains('is-open')));
  $$('#mnav a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

  const navLinks = $$('#nav a');
  const sections = navLinks.map((a) => { const h = a.getAttribute('href'); return h.startsWith('#') ? $(h) : null; }).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        navLinks.forEach((a) => a.setAttribute('aria-current', String(a.getAttribute('href') === '#' + en.target.id)));
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach((s) => spy.observe(s));
  }

  /* ------------------------------------------------------------------
     Hero: Die Bühne folgt dem Mauszeiger, die Schalter heben eine Ebene hervor
  ------------------------------------------------------------------ */
  const stage = $('#stage');
  if (stage) {
    let tx = 0, ty = 0, cx = 0, cy = 0, raf = 0, inView = true;
    const apply = () => {
      stage.style.setProperty('--px', cx.toFixed(3));
      stage.style.setProperty('--py', cy.toFixed(3));
    };
    const tick = () => {
      cx += (tx - cx) * 0.08;
      cy += (ty - cy) * 0.08;
      apply();
      raf = (Math.abs(tx - cx) > 0.002 || Math.abs(ty - cy) > 0.002) ? requestAnimationFrame(tick) : 0;
    };
    if (fine.matches && !reduce.matches) {
      window.addEventListener('pointermove', (e) => {
        tx = (e.clientX / window.innerWidth - 0.5) * 2;
        ty = (e.clientY / window.innerHeight - 0.5) * 2;
        const r = stage.getBoundingClientRect();
        stage.style.setProperty('--glx', clamp((e.clientX - r.left) / r.width * 100, 0, 100).toFixed(1) + '%');
        stage.style.setProperty('--gly', clamp((e.clientY - r.top) / r.height * 100, 0, 100).toFixed(1) + '%');
        if (!raf && inView) raf = requestAnimationFrame(tick);
      }, { passive: true });
      new IntersectionObserver(([en]) => { inView = en.isIntersecting; }).observe(stage);
    }
    $$('.chip', stage).forEach((c) => {
      const on = () => stage.setAttribute('data-focus', c.dataset.focus);
      const off = () => stage.removeAttribute('data-focus');
      c.addEventListener('mouseenter', on);
      c.addEventListener('focus', on);
      c.addEventListener('mouseleave', off);
      c.addEventListener('blur', off);
    });
  }

  /* ------------------------------------------------------------------
     Karussell "Fertige Websites": Pfeile, Tabs, Tastatur, Wischen
  ------------------------------------------------------------------ */
  const flow = $('#flow');
  if (flow) {
    const items = $$('.flow-item', flow);
    const tabs = $$('.ftab');
    const panels = $$('.fpanel');
    const n = items.length;
    const prevD = items.map(() => 0);
    let cur = 0;
    const wrap = (i) => ((i % n) + n) % n;

    const render = (instant) => {
      items.forEach((it, i) => {
        let d = i - cur;
        if (d > n / 2) d -= n;
        if (d < -n / 2) d += n;
        const jump = instant || Math.abs(d - prevD[i]) > 2;
        if (jump) {
          it.classList.add('jump');
          requestAnimationFrame(() => requestAnimationFrame(() => it.classList.remove('jump')));
        }
        it.style.setProperty('--d', d);
        it.style.zIndex = String(10 - Math.abs(d));
        prevD[i] = d;
      });
      tabs.forEach((t, i) => {
        t.setAttribute('aria-selected', String(i === cur));
        t.tabIndex = i === cur ? 0 : -1;
      });
      panels.forEach((p, i) => { p.hidden = i !== cur; });
    };
    const go = (i) => { cur = wrap(i); render(false); };
    render(true);

    $('.flow-prev', flow).addEventListener('click', () => go(cur - 1));
    $('.flow-next', flow).addEventListener('click', () => go(cur + 1));
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => go(i));
      t.addEventListener('keydown', (e) => {
        if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
        e.preventDefault();
        const next = wrap(cur + (e.key === 'ArrowRight' ? 1 : -1));
        go(next);
        tabs[next].focus();
      });
    });
    flow.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
      else if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
      else if (e.key === 'Home') { e.preventDefault(); go(0); }
      else if (e.key === 'End') { e.preventDefault(); go(n - 1); }
    });

    let sx = 0, dx = 0, down = false, moved = false;
    flow.addEventListener('pointerdown', (e) => {
      if (e.target.closest('.flow-btn')) return;
      down = true; moved = false; sx = e.clientX; dx = 0;
    });
    window.addEventListener('pointermove', (e) => {
      if (!down) return;
      dx = e.clientX - sx;
      if (Math.abs(dx) > 8) moved = true;
    }, { passive: true });
    window.addEventListener('pointerup', () => {
      if (!down) return;
      down = false;
      if (moved && Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1));
    });
    flow.addEventListener('click', (e) => {
      if (moved) { moved = false; return; }
      const it = e.target.closest('.flow-item');
      if (it) go(Number(it.dataset.i));
    });
  }

  /* ------------------------------------------------------------------
     Kampagnen: die Balken wachsen beim ersten Sichtkontakt, Preise zählen hoch
  ------------------------------------------------------------------ */
  const stairs = $('#stairs');
  if (stairs) {
    const fmt = (v) => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, '’');
    const run = () => {
      stairs.classList.add('in');
      if (reduce.matches) return;
      $$('[data-count]', stairs).forEach((el, i) => {
        const to = Number(el.dataset.count);
        const t0 = performance.now() + 150 + i * 140;
        const step = (now) => {
          const k = clamp((now - t0) / 1100, 0, 1);
          el.textContent = fmt(to * (1 - Math.pow(1 - k, 3)));
          if (k < 1) requestAnimationFrame(step);
        };
        el.textContent = fmt(0);
        requestAnimationFrame(step);
      });
    };
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(([en]) => { if (en.isIntersecting) { run(); io.disconnect(); } }, { threshold: 0.25 });
      io.observe(stairs);
    } else { run(); }
  }

  /* ------------------------------------------------------------------
     Grafiken: Kacheln neigen sich zum Mauszeiger, Spalten laufen versetzt
  ------------------------------------------------------------------ */
  const wall = $('#wall');
  if (wall && !reduce.matches) {
    if (fine.matches) {
      $$('.tile', wall).forEach((t) => {
        const g = $('.gx', t);
        t.addEventListener('pointermove', (e) => {
          const r = t.getBoundingClientRect();
          const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
          t.classList.add('hot');
          t.style.setProperty('--ry', ((x - 0.5) * 14).toFixed(2) + 'deg');
          t.style.setProperty('--rx', ((0.5 - y) * 14).toFixed(2) + 'deg');
          g.style.setProperty('--gx', (x * 100).toFixed(1) + '%');
          g.style.setProperty('--gy', (y * 100).toFixed(1) + '%');
          g.style.setProperty('--go', '1');
        });
        t.addEventListener('pointerleave', () => {
          t.classList.remove('hot');
          t.style.setProperty('--rx', '0deg');
          t.style.setProperty('--ry', '0deg');
          g.style.setProperty('--go', '0');
        });
      });
    }
    let busy = false;
    const upd = () => {
      busy = false;
      const r = wall.getBoundingClientRect();
      const vh = window.innerHeight;
      wall.style.setProperty('--sp', clamp((vh / 2 - (r.top + r.height / 2)) / (vh / 2 + r.height / 2), -1, 1).toFixed(3));
    };
    window.addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(upd); } }, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  }

  /* ------------------------------------------------------------------
     Marketingservices: Filter
  ------------------------------------------------------------------ */
  const stabs = $$('.stab');
  const rows = $$('.svc-row');
  stabs.forEach((b) => b.addEventListener('click', () => {
    stabs.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    let k = 0;
    rows.forEach((r) => {
      const show = b.dataset.cat === 'Alle' || r.dataset.cat === b.dataset.cat;
      r.hidden = !show;
      if (show) r.style.setProperty('--i', k++);
    });
  }));

  /* ------------------------------------------------------------------
     Ablauf: der aktive Schritt schaltet die Portal-Vorschau um
  ------------------------------------------------------------------ */
  const stepsEl = $('#steps');
  const pv = $('#pv');
  if (stepsEl && pv) {
    const steps = $$('.step', stepsEl);
    const screens = $$('.pv-screen', pv);
    const setStep = (n) => {
      steps.forEach((s, i) => { s.classList.toggle('is-active', i === n); s.classList.toggle('is-done', i < n); });
      screens.forEach((sc, i) => sc.classList.toggle('on', i === n));
      pv.dataset.step = String(n + 1);
    };
    steps.forEach((s, i) => s.addEventListener('click', () => setStep(i)));
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) setStep(steps.indexOf(en.target)); });
      }, { rootMargin: '-42% 0px -42% 0px' });
      steps.forEach((s) => io.observe(s));
      const io2 = new IntersectionObserver(([en]) => { if (en.isIntersecting) { pv.classList.add('in'); io2.disconnect(); } }, { threshold: 0.2 });
      io2.observe(pv);
    } else { pv.classList.add('in'); }

    if (fine.matches && !reduce.matches) {
      let tx = 0, ty = 0, cx = 0, cy = 0, raf = 0;
      const tick = () => {
        cx += (tx - cx) * 0.1; cy += (ty - cy) * 0.1;
        pv.style.setProperty('--px', cx.toFixed(3));
        pv.style.setProperty('--py', cy.toFixed(3));
        raf = (Math.abs(tx - cx) > 0.002 || Math.abs(ty - cy) > 0.002) ? requestAnimationFrame(tick) : 0;
      };
      pv.addEventListener('pointermove', (e) => {
        const r = pv.getBoundingClientRect();
        tx = clamp((e.clientX - r.left) / r.width * 2 - 1, -1, 1);
        ty = clamp((e.clientY - r.top) / r.height * 2 - 1, -1, 1);
        if (!raf) raf = requestAnimationFrame(tick);
      });
      pv.addEventListener('pointerleave', () => { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(tick); });
    }
  }

  /* ------------------------------------------------------------------
     Emblem: das Logo-Schild aus gestapelten Scheiben als 3D-Körper
  ------------------------------------------------------------------ */
  const emb = $('#emb');
  if (emb) {
    const face = $('.emb-face', emb);
    const N = 14, depth = 64;
    for (let i = 1; i <= N; i++) {
      const c = face.cloneNode(true);
      c.style.transform = 'translateZ(' + (-i * depth / N).toFixed(1) + 'px)';
      c.style.opacity = (1 - (i / (N + 2)) * 0.85).toFixed(2);
      emb.appendChild(c);
    }
    const cta = emb.closest('.cta');
    if (cta && fine.matches && !reduce.matches) {
      cta.addEventListener('pointermove', (e) => {
        const r = cta.getBoundingClientRect();
        emb.style.setProperty('--ex', ((e.clientX - r.left) / r.width * 2 - 1).toFixed(3));
        emb.style.setProperty('--ey', ((e.clientY - r.top) / r.height * 2 - 1).toFixed(3));
      });
    }
  }

  /* ------------------------------------------------------------------
     Impressum und Datenschutz, Jahreszahl
  ------------------------------------------------------------------ */
  $$('[data-open]').forEach((b) => b.addEventListener('click', () => {
    const d = document.getElementById(b.dataset.open);
    if (d && typeof d.showModal === 'function') d.showModal();
  }));
  $$('dialog.dlg').forEach((d) => d.addEventListener('click', (e) => { if (e.target === d) d.close(); }));
  // Rechtstexte direkt verlinkbar, z. B. aus dem Portal: /#impressum, /#datenschutz, /#rechtliches
  const legal = { '#impressum': 'dlg-imp', '#datenschutz': 'dlg-dsg', '#rechtliches': 'dlg-rh', '#agb': 'dlg-rh' };
  const openFromHash = () => {
    const d = document.getElementById(legal[location.hash]);
    if (d && !d.open && typeof d.showModal === 'function') d.showModal();
  };
  openFromHash();
  window.addEventListener('hashchange', openFromHash);
  // Ein Rechtstext öffnet den anderen: zuerst den aktuellen schliessen
  $$('dialog [data-open]').forEach((b) => b.addEventListener('click', () => {
    const cur = b.closest('dialog');
    if (cur && cur.id !== b.dataset.open) cur.close();
  }, true));

  /* ------------------------------------------------------------------
     Branchen: Karten drehen sich beim Antippen (Handy) oder mit Enter
  ------------------------------------------------------------------ */
  $$('.ind').forEach((c) => {
    c.addEventListener('click', () => { if (!fine.matches) c.classList.toggle('flip'); });
    c.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); c.classList.toggle('flip'); }
    });
  });

  const yr = $('#yr');
  if (yr) yr.textContent = String(new Date().getFullYear());
})();
