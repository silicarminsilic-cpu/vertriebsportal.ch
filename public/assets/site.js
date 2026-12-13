/* vertriebsportal.ch – Website-Skript (ohne Bibliotheken) */
(function () {
  'use strict';
  var CART_KEY = 'vertriebsportal:cart';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // Alte Anker der früheren Startseite auf die neuen Rechtsseiten leiten
  var legacy = { '#rechtliches': '/rechtliche-hinweise/', '#datenschutz': '/datenschutz/', '#impressum': '/impressum/' };
  if (location.pathname === '/' && legacy[location.hash]) { location.replace(legacy[location.hash]); return; }

  // ---------- Messung: nur dataLayer, kein externes Skript, keine Personendaten
  window.dataLayer = window.dataLayer || [];
  function track(event, params) { try { window.dataLayer.push(Object.assign({ event: event }, params || {})); } catch (e) {} }
  window.vpTrack = track;
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-track]');
    if (a) track(a.getAttribute('data-track'), { label: a.getAttribute('data-label') || a.textContent.trim().slice(0, 60) });
    var t = ev.target.closest('a[href^="tel:"],a[href^="mailto:"],a[href*="wa.me"]');
    if (t) track('contact_click', { method: t.href.split(':')[0].replace('https', 'whatsapp') });
  });
  if ($('[data-list]')) track('view_item_list', { item_list_name: $('[data-list]').getAttribute('data-list') });
  var vi = $('[data-view-item]');
  if (vi) track('view_item', { currency: 'CHF', value: Number(vi.getAttribute('data-price')), items: [{ item_id: vi.getAttribute('data-view-item'), item_name: vi.getAttribute('data-name') }] });

  // ---------- Menüs
  var burger = $('.burger'), mnav = $('#mnav');
  if (burger && mnav) burger.addEventListener('click', function () {
    var open = burger.getAttribute('aria-expanded') !== 'true';
    burger.setAttribute('aria-expanded', open); mnav.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  });
  $$('.nav-dd').forEach(function (dd) {
    var btn = $('button', dd), panel = $('.dd', dd);
    function set(open) { btn.setAttribute('aria-expanded', open); panel.classList.toggle('open', open); }
    btn.addEventListener('click', function (e) { e.stopPropagation(); set(btn.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) set(false); });
    dd.addEventListener('keydown', function (e) { if (e.key === 'Escape') { set(false); btn.focus(); } });
  });

  // ---------- Warenkorb (gleiches Format wie das Kundenportal)
  function loadCart() { try { return JSON.parse(localStorage.getItem(CART_KEY) || '[]') || []; } catch (e) { return []; } }
  function saveCart(c) { try { localStorage.setItem(CART_KEY, JSON.stringify(c)); return true; } catch (e) { return false; } }
  function badge() {
    var n = loadCart().reduce(function (s, c) { return s + (c.quantity || 0); }, 0);
    $$('.cart-n').forEach(function (el) { el.textContent = n; el.hidden = n === 0; });
    $$('.cart-btn').forEach(function (el) { el.setAttribute('aria-label', n ? 'Warenkorb, ' + n + ' Produkt' + (n === 1 ? '' : 'e') : 'Warenkorb, leer'); });
  }
  badge();
  window.addEventListener('storage', badge);

  $$('[data-add]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('[data-buy]') || document;
      var sel = $('select[name=branche]', box);
      var variant = btn.getAttribute('data-variant') || (sel ? sel.value : '');
      if (sel && !variant) {
        sel.setAttribute('aria-invalid', 'true'); var er = $('.err', sel.parentNode); if (er) er.hidden = false; sel.focus(); return;
      }
      if (sel) { sel.removeAttribute('aria-invalid'); var er2 = $('.err', sel.parentNode); if (er2) er2.hidden = true; }
      var q = $('input[name=qty]', box);
      var qty = Math.max(1, Math.min(99, parseInt(q ? q.value : '1', 10) || 1));
      var cat = btn.getAttribute('data-cat'), id = btn.getAttribute('data-id');
      var key = cat + ':' + id + (variant ? ':' + variant : '');
      var cart = loadCart(), ex = cart.filter(function (c) { return c.key === key; })[0];
      var price = Number(btn.getAttribute('data-price'));
      if (ex) ex.quantity += qty;
      else cart.push({ key: key, category: cat, productId: id, title: btn.getAttribute('data-title'), unitPrice: price,
        unit: btn.getAttribute('data-unit'), quantity: qty, minQty: 1, variant: variant, noDiscount: btn.getAttribute('data-nodiscount') === '1' });
      var ok = saveCart(cart); badge();
      track('add_to_cart', { currency: 'CHF', value: price * qty, items: [{ item_id: id, item_name: btn.getAttribute('data-title'), item_variant: variant, quantity: qty }] });
      var msg = $('.added', box) || $('#added-global');
      if (msg) {
        msg.innerHTML = ok ? '<strong>' + esc(btn.getAttribute('data-title')) + '</strong> liegt im Warenkorb. <a href="/portal/#warenkorb" data-track="begin_checkout">Zum Warenkorb und zur Bestellung</a>'
          : 'Dein Browser erlaubt keinen Warenkorb. Bitte bestelle direkt im <a href="/portal/#registrieren">Kundenportal</a>.';
        msg.classList.add('show'); msg.setAttribute('role', 'status');
      }
    });
  });
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  // ---------- Website-Beispiele filtern
  $$('[data-tabs]').forEach(function (wrap) {
    var btns = $$('[role=tab]', wrap), cards = $$('[data-group]', wrap.parentNode);
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        btns.forEach(function (x) { x.setAttribute('aria-selected', x === b); x.tabIndex = x === b ? 0 : -1; });
        var g = b.getAttribute('data-filter');
        cards.forEach(function (c) { c.hidden = g !== 'alle' && c.getAttribute('data-group') !== g; });
        track('filter_branche', { filter: g });
      });
      b.addEventListener('keydown', function (e) {
        var i = btns.indexOf(b);
        if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
          e.preventDefault(); var n = btns[(i + (e.key === 'ArrowRight' ? 1 : btns.length - 1)) % btns.length]; n.focus(); n.click();
        }
      });
    });
  });

  // ---------- Projektanfrage
  var form = $('#anfrage-form');
  if (form) {
    var started = Date.now();
    var params = new URLSearchParams(location.search);
    var ziel = params.get('ziel');
    if (ziel) $$('input[name=ziel]', form).forEach(function (i) { if (i.value === ziel) i.checked = true; });
    var prod = params.get('produkt');
    if (prod && form.elements.interesse) form.elements.interesse.value = prod.slice(0, 80);
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var ok = true;
      $$('[data-required]', form).forEach(function (el) {
        var v = el.value.trim(), bad = !v || (el.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v));
        el.setAttribute('aria-invalid', bad); var er = $('#' + el.id + '-err'); if (er) er.hidden = !bad;
        if (bad && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      var data = {};
      new FormData(form).forEach(function (v, k) { if (k === 'ziel') { (data.ziel = data.ziel || []).push(v); } else data[k] = v; });
      data.elapsed = Date.now() - started;
      data.quelle = document.referrer ? 'extern' : 'direkt';
      var btn = $('button[type=submit]', form), okBox = $('#anfrage-ok'), errBox = $('#anfrage-err');
      okBox.hidden = true; errBox.hidden = true; btn.disabled = true; btn.setAttribute('aria-busy', 'true'); btn.textContent = 'Wird gesendet …';
      fetch('/api/inquiry', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok) throw new Error(res.j.error || 'Die Anfrage konnte nicht gesendet werden.');
          form.reset(); form.hidden = true; okBox.hidden = false; okBox.focus();
          track('generate_lead', { form: 'projektanfrage' });
        })
        .catch(function (e) {
          errBox.textContent = e.message + ' Du erreichst uns auch unter support@vertriebsportal.ch oder +423 798 77 33.';
          errBox.hidden = false; errBox.focus();
        })
        .then(function () { btn.disabled = false; btn.removeAttribute('aria-busy'); btn.textContent = 'Anfrage senden'; });
    });
  }

  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
