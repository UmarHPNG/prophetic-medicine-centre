/* Prophetic Medicine Centre — front-end behaviour.
 * No framework. Each feature boots only if its markup is on the page.
 * Storage is per-browser convenience only (cart, reading list, demo bookings).
 */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var body = document.body;
  var LANG = body.dataset.lang || 'en';
  var ROOT = body.dataset.root || '';
  var ASSETS = body.dataset.assets || '';
  var I = {};
  try { I = JSON.parse($('#i18n').textContent); } catch (e) {}
  var RTL = document.documentElement.dir === 'rtl';
  var NUM = LANG === 'ar' ? 'ar-SA-u-nu-latn' : 'en-GB';

  /* Back-end hook. Set window.PMC_CONFIG = { endpoint: 'https://api.example.org' } (see README):
   * every form, order and booking is POSTed to endpoint + '/' + kind as JSON. */
  var CFG = window.PMC_CONFIG || {};
  function send(kind, payload) {
    if (!CFG.endpoint) return Promise.resolve({ ok: true });
    return fetch(CFG.endpoint.replace(/\/$/, '') + '/' + kind, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(Object.assign({ lang: LANG, page: body.dataset.page }, payload)) })
      .then(function (r) { return { ok: r.ok }; }).catch(function () { return { ok: false }; });
  }
  function formData(f) { var o = {}; $$('input, select, textarea', f).forEach(function (el) { if (el.name && el.type !== 'file') o[el.name] = el.type === 'checkbox' ? el.checked : el.value; }); return o; }

  var store = {
    get: function (k, d) { try { var v = localStorage.getItem('pmc.' + k); return v ? JSON.parse(v) : d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('pmc.' + k, JSON.stringify(v)); } catch (e) {} },
    sget: function (k) { try { return JSON.parse(sessionStorage.getItem('pmc.' + k)); } catch (e) { return null; } },
    sset: function (k, v) { try { sessionStorage.setItem('pmc.' + k, JSON.stringify(v)); } catch (e) {} }
  };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); };
  var money = function (n) { var s = Number(n).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); return LANG === 'ar' ? s + ' ر.س' : s + ' SAR'; };
  var json = function (id) { var el = document.getElementById(id); if (!el) return null; try { return JSON.parse(el.textContent); } catch (e) { return null; } };
  var ref = function (p) { return p + '-' + Date.now().toString(36).toUpperCase().slice(-6); };
  var emailOk = function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); };

  /* ---------------------------------------------------------- toast */
  var toastEl = $('[data-toast]'), toastT;
  function toast(html) {
    if (!toastEl) return;
    toastEl.innerHTML = html; toastEl.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { toastEl.hidden = true; }, 3800);
  }

  /* ---------------------------------------------------------- header: mega menus */
  var openMega = null;
  function closeMega() {
    if (!openMega) return;
    openMega.btn.setAttribute('aria-expanded', 'false'); openMega.panel.hidden = true; openMega = null;
  }
  $$('[data-mega]').forEach(function (btn) {
    var panel = document.getElementById(btn.dataset.mega);
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var was = openMega && openMega.btn === btn;
      closeMega(); closeSearch();
      if (!was) { btn.setAttribute('aria-expanded', 'true'); panel.hidden = false; openMega = { btn: btn, panel: panel }; }
    });
    panel.addEventListener('click', function (e) { e.stopPropagation(); });
  });
  document.addEventListener('click', function () { closeMega(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      if (openMega) { var b = openMega.btn; closeMega(); b.focus(); }
      closeSearch(); closeDrawer();
    }
  });

  /* ---------------------------------------------------------- search popover + quick results */
  var sBtn = $('[data-search-toggle]'), sPop = $('#search-pop');
  function closeSearch() { if (sPop && !sPop.hidden) { sPop.hidden = true; sBtn.setAttribute('aria-expanded', 'false'); } }
  if (sBtn) sBtn.addEventListener('click', function (e) {
    e.stopPropagation(); closeMega();
    var open = sPop.hidden; sPop.hidden = !open; sBtn.setAttribute('aria-expanded', String(open));
    if (open) { $('input', sPop).focus(); loadIndex(); }
  });
  if (sPop) sPop.addEventListener('click', function (e) { e.stopPropagation(); });
  document.addEventListener('click', function () { closeSearch(); });

  var INDEX = null, indexP = null;
  function loadIndex() {
    if (indexP) return indexP;
    indexP = fetch(ASSETS + 'search-' + LANG + '.json').then(function (r) { return r.json(); }).then(function (d) { INDEX = d; return d; }).catch(function () { INDEX = { items: [], kinds: {} }; return INDEX; });
    return indexP;
  }
  function norm(s) {
    return String(s || '').toLowerCase().replace(/[ً-ْٰـ]/g, '')
      .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/\s+/g, ' ').trim();
  }
  function search(q, kinds, grade) {
    var terms = norm(q).split(' ').filter(Boolean);
    if (!INDEX || !terms.length) return [];
    var out = [];
    INDEX.items.forEach(function (it) {
      if (kinds && kinds.indexOf(it.k) < 0) return;
      if (grade !== undefined && grade !== '' && String(it.g) !== String(grade)) return;
      var ok = terms.every(function (t) { return it.n.indexOf(t) >= 0 || it.n.indexOf(t.replace(/^ال/, '')) >= 0; });
      if (!ok) return;
      var tn = norm(it.t), score = 0;
      terms.forEach(function (t) { if (tn.indexOf(t) === 0) score += 5; else if (tn.indexOf(t) >= 0) score += 3; else score += 1; });
      out.push({ it: it, score: score });
    });
    return out.sort(function (a, b) { return b.score - a.score; }).map(function (x) { return x.it; });
  }
  function highlight(text, q) {
    var safe = esc(text);
    norm(q).split(' ').filter(function (t) { return t.length > 1; }).forEach(function (t) {
      try { safe = safe.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>'); } catch (e) {}
    });
    return safe;
  }
  function goSearch(q) { store.sset('q', q); location.href = ROOT + 'library/search.html?q=' + encodeURIComponent(q); }

  var quickForm = $('[data-quick-search]'), quickRes = $('[data-quick-results]');
  if (quickForm) {
    var qi = $('input', quickForm), active = -1;
    qi.addEventListener('input', function () {
      loadIndex().then(function () {
        var res = search(qi.value).slice(0, 6); active = -1;
        quickRes.innerHTML = res.map(function (it, i) {
          return '<a role="option" id="qr' + i + '" href="' + ROOT + it.u + '"><span>' + highlight(it.t, qi.value) + '</span><span class="small muted">' + esc(INDEX.kinds[it.k] || '') + '</span></a>';
        }).join('') + (qi.value.trim() && !res.length ? '<p class="small muted">' + esc(I.noResults) + '</p>' : '');
      });
    });
    qi.addEventListener('keydown', function (e) {
      var links = $$('a', quickRes); if (!links.length) return;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault(); active = (active + (e.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
        links.forEach(function (l, i) { l.classList.toggle('active', i === active); });
        qi.setAttribute('aria-activedescendant', links[active].id);
      } else if (e.key === 'Enter' && active >= 0) { e.preventDefault(); links[active].click(); }
    });
    quickForm.addEventListener('submit', function (e) { e.preventDefault(); if (qi.value.trim()) goSearch(qi.value.trim()); });
  }
  $$('[data-to-search]').forEach(function (f) { f.addEventListener('submit', function (e) { e.preventDefault(); var v = $('input', f).value.trim(); if (v) goSearch(v); }); });

  /* ---------------------------------------------------------- drawer */
  var drawer = $('#drawer'), dOpen = $('[data-drawer-open]');
  function closeDrawer() { if (drawer && !drawer.hidden) { drawer.hidden = true; body.style.overflow = ''; if (dOpen) { dOpen.setAttribute('aria-expanded', 'false'); dOpen.focus(); } } }
  if (dOpen) dOpen.addEventListener('click', function () { drawer.hidden = false; body.style.overflow = 'hidden'; dOpen.setAttribute('aria-expanded', 'true'); $('a, button', drawer.querySelector('.drawer-panel')).focus(); });
  $$('[data-drawer-close]').forEach(function (b) { b.addEventListener('click', closeDrawer); });
  if (drawer) drawer.addEventListener('keydown', function (e) {
    if (e.key !== 'Tab') return;
    var f = $$('a, button, summary', drawer).filter(function (x) { return x.offsetParent !== null; });
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  });

  /* ---------------------------------------------------------- language preference */
  $$('[data-setlang]').forEach(function (a) { a.addEventListener('click', function () { store.set('lang', a.dataset.setlang); try { localStorage.setItem('pmc.lang', a.dataset.setlang); } catch (e) {} }); });
  try { localStorage.setItem('pmc.lang', LANG); } catch (e) {}

  /* ---------------------------------------------------------- cookie consent */
  var ck = $('[data-cookie]');
  if (ck && !store.get('consent')) ck.hidden = false;
  $$('[data-cookie-accept],[data-cookie-reject]').forEach(function (b) {
    b.addEventListener('click', function () { store.set('consent', { analytics: b.hasAttribute('data-cookie-accept'), marketing: false }); ck.hidden = true; });
  });
  var ckForm = $('[data-cookie-form]');
  if (ckForm) {
    var c = store.get('consent', {});
    ckForm.analytics.checked = !!c.analytics; ckForm.marketing.checked = !!c.marketing;
    ckForm.addEventListener('submit', function (e) {
      e.preventDefault(); store.set('consent', { analytics: ckForm.analytics.checked, marketing: ckForm.marketing.checked });
      if (ck) ck.hidden = true;
      $('[data-form-msg]', ckForm).textContent = LANG === 'en' ? 'Preferences saved.' : 'حُفظت التفضيلات.';
    });
  }

  /* ---------------------------------------------------------- forms */
  function validate(form) {
    var first = null;
    $$('[required]', form).forEach(function (el) {
      if (el.closest('[hidden]')) return;
      var bad = el.type === 'checkbox' ? !el.checked : !el.value.trim() || (el.type === 'email' && !emailOk(el.value));
      el.setAttribute('aria-invalid', bad ? 'true' : 'false');
      var holder = el.closest('.field'), err = holder && $('.err', holder);
      if (err) err.textContent = bad ? (el.type === 'email' && el.value ? I.badEmail : I.required) : '';
      if (bad && !first) first = el;
    });
    if (first) first.focus();
    return !first;
  }
  $$('[data-demo-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('[data-form-msg]', f);
      if (!validate(f)) { if (msg) msg.textContent = I.formErr; return; }
      send(f.dataset.kind || 'form', formData(f)).then(function () { if (msg) msg.textContent = f.dataset.ok || I.formOk; f.reset(); });
    });
  });
  $$('[data-newsletter]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var wrap = f.parentNode, input = $('input[type=email]', f), consent = $('[data-news-consent]', wrap) || $('[data-news-consent]', f), msg = $('[data-news-msg]', wrap) || $('[data-news-msg]', f);
      if (!emailOk(input.value)) { msg.textContent = I.badEmail; input.focus(); return; }
      if (consent && !consent.checked) { msg.textContent = I.subConsent; consent.focus(); return; }
      send('newsletter', { email: input.value }).then(function () { msg.textContent = I.subOk; input.value = ''; });
    });
  });

  /* ---------------------------------------------------------- table of contents highlight */
  var tocLinks = $$('[data-toc]');
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var map = {};
    tocLinks.forEach(function (a) { var t = document.getElementById(a.getAttribute('href').slice(1)); if (t) map[t.id] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting && map[en.target.id]) { tocLinks.forEach(function (a) { a.classList.remove('on'); }); map[en.target.id].classList.add('on'); } });
    }, { rootMargin: '-20% 0px -70% 0px' });
    Object.keys(map).forEach(function (id) { io.observe(document.getElementById(id)); });
  }

  /* ---------------------------------------------------------- generic chip filters */
  $$('[data-filter-group]').forEach(function (grp) {
    var key = grp.dataset.filterGroup, scope = grp.closest('.wrap') || document;
    var list = $('[data-filter-list]', scope), empty = $('[data-filter-empty]', scope);
    function apply(v) {
      $$('[data-filter]', grp).forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === v)); });
      var shown = 0;
      $$(':scope > [data-' + key + ']', list).forEach(function (el) { var ok = v === 'all' || (' ' + el.dataset[key] + ' ').indexOf(' ' + v + ' ') > -1; el.hidden = !ok; if (ok) shown++; });
      if (empty) empty.hidden = shown > 0;
    }
    grp.addEventListener('click', function (e) { var b = e.target.closest('[data-filter]'); if (b) apply(b.dataset.filter); });
    var h = location.hash.slice(1); if (h && $('[data-filter="' + h + '"]', grp)) apply(h);
  });

  /* ---------------------------------------------------------- generic side-tab apps (portal, account, clinician) */
  $$('[data-tabs-app]').forEach(function (app) {
    var tabs = $$('[data-app-tab]', app);
    function show(id, push) {
      var hit = tabs.some(function (t) { return t.dataset.appTab === id; }); if (!hit) return;
      tabs.forEach(function (t) { if (t.dataset.appTab === id) t.setAttribute('aria-current', 'page'); else t.removeAttribute('aria-current'); });
      $$('[data-app-panel]', app).forEach(function (p) { p.hidden = p.dataset.appPanel !== id; });
      if (push) { try { history.replaceState(null, '', '#' + id); } catch (e) {} }
      app.dispatchEvent(new CustomEvent('tab', { detail: id }));
    }
    tabs.forEach(function (t) { t.addEventListener('click', function () { show(t.dataset.appTab, true); }); });
    $$('[data-goto]', app).forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); show(a.dataset.goto, true); }); });
    if (location.hash) show(location.hash.slice(1));
    window.addEventListener('hashchange', function () { show(location.hash.slice(1)); });
  });

  /* ---------------------------------------------------------- reading list */
  function reading() { return store.get('reading', []); }
  function paintSave(b) {
    var on = reading().some(function (r) { return r.id === b.dataset.save; });
    b.setAttribute('aria-pressed', String(on));
    var label = b.lastChild; if (label && label.nodeType === 3) label.textContent = on ? I.saved : b.dataset.label;
  }
  $$('[data-save]').forEach(function (b) {
    b.dataset.label = b.lastChild.textContent; paintSave(b);
    b.addEventListener('click', function () {
      var list = reading(), id = b.dataset.save, i = list.findIndex(function (r) { return r.id === id; });
      if (i >= 0) list.splice(i, 1); else list.push({ id: id, title: b.dataset.saveTitle, url: b.dataset.saveUrl });
      store.set('reading', list); paintSave(b);
    });
  });

  /* ---------------------------------------------------------- cart core */
  function cart() { return store.get('cart', {}); }
  function setCart(c) { store.set('cart', c); paintCount(); }
  function paintCount() {
    var n = 0, c = cart(); Object.keys(c).forEach(function (k) { n += c[k]; });
    $$('[data-cart-count]').forEach(function (el) { el.textContent = n; el.hidden = n === 0; });
  }
  paintCount();
  $$('[data-add]').forEach(function (b) {
    b.addEventListener('click', function () {
      var q = 1, qi = b.hasAttribute('data-add-qty') && $('[data-qty-input]');
      if (qi) q = Math.max(1, parseInt(qi.value, 10) || 1);
      var c = cart(); c[b.dataset.add] = (c[b.dataset.add] || 0) + q; setCart(c);
      toast(esc(I.added) + ' <a href="' + ROOT + 'shop/cart.html">' + esc(I.viewCart) + '</a>');
      $$('[data-cart-count]').forEach(function (el) { el.classList.remove('bump'); void el.offsetWidth; el.classList.add('bump'); });
      if (!b.dataset.label) b.dataset.label = b.innerHTML;
      b.classList.add('is-done'); b.innerHTML = '<span class="tick" aria-hidden="true">✓</span> ' + esc(LANG === 'en' ? 'Added' : 'أُضيف');
      clearTimeout(b._t); b._t = setTimeout(function () { b.classList.remove('is-done'); b.innerHTML = b.dataset.label; }, 1800);
    });
  });
  $$('[data-qty]').forEach(function (b) {
    b.addEventListener('click', function () {
      var i = $('[data-qty-input]'), max = parseInt(i.max, 10) || 99;
      i.value = Math.min(max, Math.max(1, (parseInt(i.value, 10) || 1) + parseInt(b.dataset.qty, 10)));
    });
  });
  $$('[data-fx]').forEach(function (el) {
    var sar = parseFloat(el.dataset.fx);
    el.textContent = LANG === 'en' ? '≈ $' + (sar * 0.2667).toFixed(2) + ' USD or £' + (sar * 0.2105).toFixed(2) + ' GBP, charged in SAR.' : '≈ ' + (sar * 0.2667).toFixed(2) + ' دولار أو ' + (sar * 0.2105).toFixed(2) + ' جنيه إسترليني، ويُخصم المبلغ بالريال.';
  });

  var CAT = json('catalog');
  function artFor(icon) { var t = $('[data-art="' + icon + '"]'); return t ? t.innerHTML : ''; }
  function totals(region, discount) {
    var c = cart(), sub = 0, blocked = [];
    Object.keys(c).forEach(function (k) { var p = CAT.products[k]; if (!p) return; sub += p.price * c[k]; if (p.ship.indexOf(region) < 0) blocked.push(p.name); });
    var disc = discount ? Math.round(sub * 0.10 * 100) / 100 : 0;
    var shipBase = CAT.regions[region] ? CAT.regions[region].ship : 0;
    var ship = sub === 0 ? 0 : (region === 'SA' && sub - disc >= 300 ? 0 : shipBase);
    var vat = Math.round((sub - disc + ship) * CAT.vat * 100) / 100;
    return { sub: sub, disc: disc, ship: ship, vat: vat, total: sub - disc + ship + vat, blocked: blocked, count: Object.keys(c).length };
  }
  function paintTotals(el, T) {
    el.innerHTML = '<div><dt>' + esc(CAT.lbl.subtotal) + '</dt><dd>' + money(T.sub) + '</dd></div>' +
      (T.disc ? '<div><dt>' + esc(CAT.lbl.discount) + '</dt><dd>−' + money(T.disc) + '</dd></div>' : '') +
      '<div><dt>' + esc(CAT.lbl.shipping) + '</dt><dd>' + (T.ship ? money(T.ship) : esc(CAT.lbl.free)) + '</dd></div>' +
      '<div><dt>' + esc(CAT.lbl.vat) + '</dt><dd>' + money(T.vat) + '</dd></div>' +
      '<div class="total"><dt>' + esc(CAT.lbl.total) + '</dt><dd>' + money(T.total) + '</dd></div>';
  }

  /* cart page */
  var cartPage = $('[data-cart-page]');
  if (cartPage && CAT) {
    var regSel = $('[data-region]', cartPage), discOn = !!store.sget('disc');
    regSel.value = store.get('region', 'SA');
    function renderCart() {
      var c = cart(), keys = Object.keys(c), lines = $('[data-cart-lines]', cartPage);
      $('[data-cart-empty]', cartPage).hidden = keys.length > 0;
      lines.innerHTML = keys.map(function (k) {
        var p = CAT.products[k]; if (!p) return '';
        return '<div class="line-item"><span class="art">' + (p.img ? '<img src="' + p.img + '" alt="" loading="lazy">' : artFor(p.icon)) + '</span><div><a href="' + p.url + '"><b>' + esc(p.name) + '</b></a><div class="small muted">' + esc(p.size) + ' · ' + money(p.price) + '</div>' +
          (p.ship.indexOf(regSel.value) < 0 ? '<div class="small" style="color:#8A2A1D">' + esc(I.shipBlocked) + '</div>' : '') + '</div>' +
          '<div class="qty"><button type="button" data-d="' + k + '" data-v="-1" aria-label="−">−</button><input value="' + c[k] + '" aria-label="' + esc(CAT.lbl.qty) + '" readonly><button type="button" data-d="' + k + '" data-v="1" aria-label="+">+</button></div>' +
          '<div style="text-align:end"><b>' + money(p.price * c[k]) + '</b><br><button class="link-btn" type="button" data-rm="' + k + '">' + esc(I.remove) + '</button></div></div>';
      }).join('');
      var T = totals(regSel.value, discOn);
      paintTotals($('[data-totals]', cartPage), T);
      var meter = $('[data-ship-meter]', cartPage);
      if (meter) {
        var FREE = 300, spent = T.sub - T.disc, left = Math.max(0, FREE - spent);
        meter.hidden = !keys.length || regSel.value !== 'SA';
        meter.classList.toggle('done', left === 0);
        $('p', meter).innerHTML = left === 0 ? '<b>' + esc(LANG === 'en' ? 'Free delivery unlocked' : 'حصلت على توصيل مجاني') + '</b>' :
          (LANG === 'en' ? 'Add <b>' + money(left) + '</b> more for free delivery in Saudi Arabia' : 'أضف <b>' + money(left) + '</b> للحصول على توصيل مجاني داخل المملكة');
        $('.bar i', meter).style.setProperty('--w', Math.min(100, spent / FREE * 100).toFixed(1) + '%');
      }
      var warn = $('[data-ship-warn]', cartPage), btn = $('[data-checkout-btn]', cartPage);
      warn.hidden = !T.blocked.length;
      if (T.blocked.length) $('[data-ship-warn-text]', cartPage).textContent = T.blocked.join(', ') + ' — ' + I.shipBlocked;
      var off = !keys.length || T.blocked.length > 0;
      btn.setAttribute('aria-disabled', String(off)); btn.style.opacity = off ? .5 : 1; btn.style.pointerEvents = off ? 'none' : '';
    }
    cartPage.addEventListener('click', function (e) {
      var d = e.target.closest('[data-d]'), r = e.target.closest('[data-rm]'), c = cart();
      if (d) { var k = d.dataset.d, max = CAT.products[k].stock || 99; c[k] = Math.min(max, (c[k] || 0) + parseInt(d.dataset.v, 10)); if (c[k] <= 0) delete c[k]; setCart(c); renderCart(); }
      if (r) { delete c[r.dataset.rm]; setCart(c); renderCart(); }
    });
    regSel.addEventListener('change', function () { store.set('region', regSel.value); renderCart(); });
    $('[data-discount]', cartPage).addEventListener('submit', function (e) {
      e.preventDefault(); var v = $('input', e.target).value.trim().toUpperCase(), msg = $('[data-discount-msg]', cartPage);
      discOn = v === 'WELCOME10'; store.sset('disc', discOn); msg.textContent = discOn ? CAT.lbl.codeOk : CAT.lbl.codeBad; renderCart();
    });
    renderCart();
  }

  /* ---------------------------------------------------------- generic wizard engine */
  function wizard(root, opts) {
    var form = $('[data-wiz-form]', root), steps = $$('[data-step]', form), labels = $$('[data-step-label]', root);
    var actions = $('[data-wiz-actions]', root), prev = $('[data-prev]', root), next = $('[data-next]', root);
    var cur = 0, last = steps.length - 1;
    function go(i) {
      cur = i;
      steps.forEach(function (s) { s.hidden = Number(s.dataset.step) !== i; });
      labels.forEach(function (l) { var n = Number(l.dataset.stepLabel); l.className = n < i ? 'done' : n === i ? 'now' : ''; if (n === i) l.setAttribute('aria-current', 'step'); else l.removeAttribute('aria-current'); });
      prev.hidden = i === 0 || i === last; next.hidden = i >= last - 1 && opts.payStep === i || i === last;
      actions.hidden = i === last;
      if (opts.onShow) opts.onShow(i);
      var h = $('h2', steps[i]); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
      root.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    prev.addEventListener('click', function () { if (cur > 0) go(cur - 1); });
    next.addEventListener('click', function () { if (opts.check(cur)) go(cur + 1); });
    $$('[data-pay]', root).forEach(function (b) {
      b.addEventListener('click', function () {
        var fail = $('[data-pay-fail]', root);
        if (b.dataset.pay === 'fail') { fail.hidden = false; fail.focus && fail.setAttribute('tabindex', '-1'); fail.focus(); return; }
        fail.hidden = true; opts.onPaid(); go(last);
      });
    });
    return { go: go, form: form, cur: function () { return cur; } };
  }

  /* ---------------------------------------------------------- checkout */
  var co = $('[data-checkout]');
  if (co && CAT) {
    var coRegion = $('[data-region]', co); coRegion.value = store.get('region', 'SA');
    var coDisc = !!store.sget('disc');
    function paintCo() {
      var c = cart();
      $('[data-mini-lines]', co).innerHTML = Object.keys(c).length ? Object.keys(c).map(function (k) { var p = CAT.products[k]; return p ? '<div class="row between" style="padding-block:6px"><span>' + esc(p.name) + ' × ' + c[k] + '</span><span>' + money(p.price * c[k]) + '</span></div>' : ''; }).join('') : '<p class="muted">' + esc(CAT.lbl.emptyCart) + '</p>';
      var T = totals(coRegion.value, coDisc); paintTotals($('[data-totals]', co), T);
      var w = $('[data-ship-warn]', co); w.hidden = !T.blocked.length;
      if (T.blocked.length) $('[data-ship-warn-text]', co).textContent = T.blocked.join(', ') + ' — ' + I.shipBlocked;
      return T;
    }
    var paintCod = function () { var c = $('[data-cod]', co); if (!c) return; c.hidden = coRegion.value !== 'SA'; if (c.hidden) { var r = $('input', c); if (r.checked) { r.checked = false; $('input[name=paymethod]', co).checked = true; } } };
    coRegion.addEventListener('change', function () { store.set('region', coRegion.value); paintCo(); paintCod(); });
    paintCod();
    paintCo();
    var W = wizard(co, {
      payStep: 2,
      check: function (i) {
        var s = $('[data-step="' + i + '"]', co);
        if (!Object.keys(cart()).length) { toast(esc(CAT.lbl.emptyCart)); return false; }
        if (!validate(s)) return false;
        if (i === 1 && paintCo().blocked.length) return false;
        return true;
      },
      onPaid: function () {
        var T = paintCo(), id = ref('PMC'), f = W.form, c = cart();
        var order = { id: id, date: new Date().toISOString(), items: c, total: T.total, vat: T.vat, region: coRegion.value, name: f.name.value };
        var orders = store.get('orders', []); orders.unshift(order); store.set('orders', orders);
        send('order', Object.assign({ email: f.email.value, phone: f.phone.value, city: f.city.value, address: f.address.value, payment: (($('input[name=paymethod]:checked', f) || {}).value) }, order));
        $('[data-confirm-kv]', co).innerHTML = '<div><dt>' + esc(CAT.lbl.ref) + '</dt><dd dir="ltr">' + id + '</dd></div><div><dt>' + esc(CAT.lbl.invoice) + '</dt><dd dir="ltr">INV-' + id.slice(4) + '</dd></div><div class="total"><dt>' + esc(CAT.lbl.total) + '</dt><dd>' + money(T.total) + '</dd></div>';
        setCart({}); store.sset('disc', false);
      }
    });
    W.go(0);
  }

  /* ---------------------------------------------------------- account */
  var ordersEl = $('[data-orders]');
  if (ordersEl) {
    var orders = store.get('orders', []);
    if (orders.length) {
      ordersEl.innerHTML = orders.map(function (o) {
        var d = new Date(o.date).toLocaleDateString(NUM, { day: 'numeric', month: 'long', year: 'numeric' });
        return '<div class="appt"><div class="date">' + '<b>' + Object.keys(o.items).length + '</b><span class="small">' + (LANG === 'en' ? 'items' : 'منتجات') + '</span></div><div><b dir="ltr">' + o.id + '</b><div class="small muted">' + d + '</div></div><div><span class="badge">' + (LANG === 'en' ? 'Processing' : 'قيد التجهيز') + '</span> <b>' + money(o.total) + '</b></div></div>';
      }).join('');
      $('[data-invoices]').innerHTML = orders.map(function (o) { return '<div class="row between" style="padding-block:12px; border-bottom:1px solid var(--line)"><span dir="ltr">INV-' + o.id.slice(4) + '</span><span>' + (LANG === 'en' ? 'VAT ' : 'الضريبة ') + money(o.vat) + '</span><b>' + money(o.total) + '</b></div>'; }).join('');
    }
  }
  var readEl = $('[data-reading]');
  if (readEl) {
    var paintReading = function () {
      var list = reading();
      $('[data-reading-empty]').hidden = list.length > 0;
      readEl.innerHTML = list.map(function (r) { return '<div class="row between" style="padding-block:12px; border-bottom:1px solid var(--line)"><a class="link" href="' + ROOT + r.url + '">' + esc(r.title) + '</a><button class="link-btn" type="button" data-unsave="' + r.id + '">' + esc(I.remove) + '</button></div>'; }).join('');
    };
    readEl.addEventListener('click', function (e) { var b = e.target.closest('[data-unsave]'); if (!b) return; store.set('reading', reading().filter(function (r) { return r.id !== b.dataset.unsave; })); paintReading(); });
    paintReading();
  }

  /* ---------------------------------------------------------- shop filters */
  var catF = $('[data-cat-filter]'), grid = $('[data-product-grid]');
  if (catF && grid) {
    var cntEl = $('[data-cat-count]'), cur = 'all';
    var paint = function () {
      var n = 0;
      $$(':scope > div', grid).forEach(function (el) { var ok = cur === 'all' || el.dataset.cat === cur; el.hidden = !ok; if (ok) n++; });
      $$('[data-cat]', catF).forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.cat === cur)); });
      cntEl.textContent = n + ' ' + (LANG === 'en' ? (n === 1 ? 'product' : 'products') : 'منتج');
    };
    catF.addEventListener('click', function (e) { var b = e.target.closest('[data-cat]'); if (!b) return; cur = b.dataset.cat; try { history.replaceState(null, '', cur === 'all' ? location.pathname : '#' + cur); } catch (x) {} paint(); });
    $('[data-sort]').addEventListener('change', function (e) {
      var v = e.target.value, items = $$(':scope > div', grid);
      items.sort(function (a, b) { return v === 'asc' ? a.dataset.price - b.dataset.price : v === 'desc' ? (b.dataset.price % 99999) - (a.dataset.price % 99999) : a.dataset.order - b.dataset.order; });
      items.forEach(function (i) { grid.appendChild(i); });
    });
    var h = location.hash.slice(1); if (h && $('[data-cat="' + h + '"]', catF)) cur = h;
    paint();
  }

  /* ---------------------------------------------------------- practitioner filter */
  var pf = $('[data-prac-filter]');
  if (pf) {
    var pList = $$('[data-prac-list] > article'), pCount = $('[data-prac-count]');
    var run = function () {
      var c = pf.country.value, langs = $$('input[name=lang]:checked', pf).map(function (x) { return x.value; }), cats = $$('input[name=cat]:checked', pf).map(function (x) { return x.value; });
      var n = 0;
      pList.forEach(function (a) {
        var ok = (!c || a.dataset.countries.split(',').indexOf(c) >= 0) &&
          langs.every(function (l) { return a.dataset.langs.split(',').indexOf(l) >= 0; }) &&
          cats.every(function (x) { return a.dataset.cats.split(',').indexOf(x) >= 0; });
        a.hidden = !ok; if (ok) n++;
      });
      pCount.textContent = n + ' ' + (LANG === 'en' ? 'clinicians' : 'أطباء');
    };
    pf.addEventListener('change', run); run();
  }

  /* ---------------------------------------------------------- hadith library filter */
  var lf = $('[data-lib-filter]');
  if (lf) {
    var lItems = $$('[data-lib-list] > a'), lCount = $('[data-lib-count]');
    var lrun = function () {
      var q = norm(lf.q.value), kinds = $$('input[name=kind]:checked', lf).map(function (x) { return x.value; }),
        cols = $$('input[name=col]:checked', lf).map(function (x) { return x.value; }), tp = lf.topic.value, n = 0;
      lItems.forEach(function (a) {
        var ok = kinds.indexOf(a.dataset.kind) >= 0 && cols.indexOf(a.dataset.col) >= 0 &&
          (!tp || a.dataset.topics.split(',').indexOf(tp) >= 0) && (!q || norm(a.dataset.text).indexOf(q) >= 0);
        a.hidden = !ok; if (ok) n++;
      });
      lCount.textContent = n + ' ' + (LANG === 'en' ? 'entries' : 'مدخلات');
      $('[data-lib-empty]').hidden = n > 0;
    };
    lf.addEventListener('input', lrun); lf.addEventListener('change', lrun); lf.addEventListener('submit', function (e) { e.preventDefault(); });
    if (location.hash === '#quran') $$('input[name=kind]', lf).forEach(function (x) { x.checked = x.value === 'quran'; });
    lrun();
  }

  /* ---------------------------------------------------------- search page */
  var sp = $('[data-search-page]');
  if (sp) {
    var facets = $('[data-search-facets]'), resEl = $('[data-search-results]'), cnt = $('[data-search-count]'), si = $('input', sp);
    var q0 = ''; try { q0 = new URLSearchParams(location.search).get('q') || ''; } catch (e) {}
    si.value = q0 || store.sget('q') || '';
    var srun = function () {
      loadIndex().then(function () {
        var kinds = $$('input[name=k]:checked', facets).map(function (x) { return x.value; }), g = facets.g.value, q = si.value.trim();
        if (!q) { resEl.innerHTML = ''; cnt.textContent = ''; return; }
        var res = search(q, kinds, g);
        cnt.textContent = res.length + ' ' + I.results;
        resEl.innerHTML = res.length ? res.map(function (it) { return '<a class="result" href="' + ROOT + it.u + '"><span class="small" style="color:var(--olive); font-weight:600">' + esc(INDEX.kinds[it.k]) + '</span><h3>' + highlight(it.t, q) + '</h3><p>' + highlight(it.s, q) + '</p></a>'; }).join('') : '<p class="muted">' + esc(I.noResults) + '</p>';
      });
    };
    sp.addEventListener('submit', function (e) { e.preventDefault(); store.sset('q', si.value); srun(); });
    si.addEventListener('input', srun); facets.addEventListener('change', srun);
    srun();
  }

  /* ---------------------------------------------------------- home appointment finder */
  var finder = $('[data-finder]');
  if (finder) finder.addEventListener('submit', function (e) {
    e.preventDefault();
    store.sset('finder', { cat: finder.cat.value, country: finder.country.value, lang: finder.lang.value, clin: finder.clin.value });
    location.href = finder.getAttribute('action') + '#' + finder.cat.value;
  });

  /* ---------------------------------------------------------- booking wizard */
  var bk = $('[data-booking]');
  if (bk) {
    var BD = json('booking-data'), f = $('[data-wiz-form]', bk), state = { day: null, slot: null, clin: null };
    var OFF = { 'Asia/Riyadh': 3, 'Europe/London': 0 };
    var userTz; try { userTz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { userTz = 'UTC'; }
    var fmtT = function (d, tz) { try { return d.toLocaleTimeString(NUM, { hour: '2-digit', minute: '2-digit', timeZone: tz }); } catch (e) { return d.toISOString().slice(11, 16); } };
    var fmtD = function (d) { return d.toLocaleDateString(NUM, { weekday: 'long', day: 'numeric', month: 'long' }); };
    var svc = function () { return $('input[name=svc]:checked', f); };
    var mode = function () { return $('input[name=mode]:checked', f).value; };
    var hash = function (s) { var h = 0; for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0; return Math.abs(h); };

    function eligible() {
      var s = svc(), cat = s ? s.dataset.cat : null, c = f.country.value, l = f.plang.value;
      return BD.pr.filter(function (p) {
        if (p.countries.indexOf(c) < 0) return false;
        if (p.langs.indexOf(l) < 0) return false;
        if (cat && p.cats.indexOf(cat) < 0) return false;
        if (mode() === 'inperson' && (c !== 'SA' || ['p1', 'p4'].indexOf(p.id) < 0)) return false;
        return true;
      });
    }
    function slotsFor(pid, day) {
      var p = BD.pr.filter(function (x) { return x.id === pid; })[0], off = OFF[p.tz] || 0, out = [];
      var wd = day.getDay();
      if (pid === 'p3' && (wd === 5 || wd === 6)) return out;
      if (pid === 'p2' && wd === 3) return out;
      for (var h = 9; h < 17; h++) for (var m = 0; m < 60; m += 30) {
        var dt = new Date(Date.UTC(day.getFullYear(), day.getMonth(), day.getDate(), h - off, m));
        var free = hash(pid + day.toDateString() + h + ':' + m) % 3 !== 0 && dt > new Date();
        out.push({ dt: dt, free: free, pid: pid, tz: p.tz });
      }
      return out;
    }
    function paintSummary() {
      var s = svc(), set = function (k, v) { $('[data-s="' + k + '"]', bk).textContent = v || '—'; };
      set('svc', s && s.dataset.label); set('mode', mode() === 'online' ? BD.online : BD.inperson);
      set('dur', s && s.dataset.dur + ' ' + BD.min); set('fee', s && Number(s.dataset.fee) ? money(s.dataset.fee) : '—');
      var cl = state.clin && BD.pr.filter(function (p) { return p.id === state.clin; })[0];
      set('clin', state.slot ? (BD.pr.filter(function (p) { return p.id === state.slot.pid; })[0] || {}).name : (cl ? cl.name : ''));
      set('when', state.slot ? fmtD(state.slot.dt) + ', ' + fmtT(state.slot.dt, userTz) : '');
    }
    function paintElig() {
      var el = eligible(), ok = $('[data-elig-ok]', bk), none = $('[data-elig-none]', bk);
      ok.hidden = !el.length; none.hidden = !!el.length;
      $('[data-elig-text]', bk).textContent = BD.eligible.replace('{n}', el.length).replace('{c}', BD.countries[f.country.value]);
      return el.length > 0;
    }
    function paintClin() {
      var el = eligible(), box = $('[data-clin-list]', bk);
      if (state.clin && !el.some(function (p) { return p.id === state.clin; })) state.clin = null;
      box.innerHTML = '<label class="opt"><input type="radio" name="clin" value=""' + (!state.clin ? ' checked' : '') + '><span><b>' + esc(BD.anyLabel) + '</b></span></label>' +
        el.map(function (p) { return '<label class="opt"><input type="radio" name="clin" value="' + p.id + '"' + (state.clin === p.id ? ' checked' : '') + '><span class="avatar" style="width:44px;height:44px;font-size:14px" aria-hidden="true">' + p.initials + '</span><span><b>' + esc(p.title) + '</b><small>' + esc(p.name) + '</small></span></label>'; }).join('');
      var days = $('[data-days]', bk), today = new Date(); days.innerHTML = '';
      for (var i = 0; i < 7; i++) {
        var d = new Date(today.getFullYear(), today.getMonth(), today.getDate() + i);
        var b = document.createElement('button'); b.type = 'button'; b.className = 'day'; b.dataset.i = i;
        b.setAttribute('aria-pressed', String(state.day && state.day.toDateString() === d.toDateString()));
        b.innerHTML = '<span>' + d.toLocaleDateString(NUM, { weekday: 'short' }) + '</span><b>' + d.getDate() + '</b>';
        b._d = d; days.appendChild(b);
      }
      if (!state.day) { state.day = new Date(today.getFullYear(), today.getMonth(), today.getDate()); days.firstChild.setAttribute('aria-pressed', 'true'); }
      paintTimes();
    }
    function paintTimes() {
      var el = eligible(), ids = state.clin ? [state.clin] : el.map(function (p) { return p.id; });
      var all = {};
      ids.forEach(function (id) { slotsFor(id, state.day).forEach(function (s) { var k = s.dt.getTime(); if (!all[k] || (!all[k].free && s.free)) all[k] = s; }); });
      var list = Object.keys(all).sort().map(function (k) { return all[k]; });
      var box = $('[data-times]', bk), anyFree = list.some(function (s) { return s.free; });
      $('[data-no-slots]', bk).hidden = anyFree;
      box.innerHTML = list.map(function (s, i) {
        var on = state.slot && state.slot.dt.getTime() === s.dt.getTime();
        return '<button type="button" class="slot' + (on ? ' on' : '') + '" data-si="' + i + '"' + (s.free ? '' : ' disabled') + ' aria-pressed="' + on + '">' + fmtT(s.dt, userTz) + '<small>' + esc(BD.clinTz) + ' ' + fmtT(s.dt, s.tz) + '</small></button>';
      }).join('');
      box._list = list;
      $('[data-tz-note]', bk).textContent = BD.yourTz + ': ' + userTz;
    }
    bk.addEventListener('change', function (e) {
      if (e.target.name === 'mode') { $$('[data-mode-list]', bk).forEach(function (l) { l.hidden = l.dataset.modeList !== mode(); }); $$('input[name=svc]', f).forEach(function (r) { r.checked = false; }); }
      if (e.target.name === 'clin') { state.clin = e.target.value || null; state.slot = null; paintTimes(); }
      if (e.target.name === 'country' || e.target.name === 'plang') paintElig();
      if (e.target.name === 'dob') {
        var d = new Date(f.dob.value), age = (Date.now() - d) / 31557600000;
        $('[data-minor]', bk).hidden = !(age < 18);
      }
      if (e.target.name === 'rf' || e.target.name === 'rfnone') {
        if (e.target.name === 'rfnone' && e.target.checked) $$('input[name=rf]', f).forEach(function (x) { x.checked = false; });
        if (e.target.name === 'rf' && e.target.checked) f.rfnone.checked = false;
        var flagged = $$('input[name=rf]:checked', f).length > 0;
        $('[data-redflag]', bk).hidden = !flagged; $('[data-intake-fields]', bk).hidden = flagged;
      }
      paintSummary();
    });
    $('[data-days]', bk).addEventListener('click', function (e) {
      var b = e.target.closest('.day'); if (!b) return;
      $$('.day', bk).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      state.day = b._d; state.slot = null; paintTimes(); paintSummary();
    });
    $('[data-times]', bk).addEventListener('click', function (e) {
      var b = e.target.closest('.slot'); if (!b || b.disabled) return;
      state.slot = $('[data-times]', bk)._list[Number(b.dataset.si)];
      $$('.slot', bk).forEach(function (x) { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', String(x === b)); });
      $('[data-err="slot"]', bk).textContent = ''; paintSummary();
    });
    $('[data-send-code]', bk).addEventListener('click', function () { send('otp', { phone: f.phone.value }); $('[data-err="code"]', bk).textContent = BD.codeSent; });
    $('[data-waitlist]', bk).addEventListener('click', function () { var v = f.waitlist.value; if (emailOk(v)) send('waitlist', { email: v, country: f.country.value }); $('[data-waitlist-msg]', bk).textContent = emailOk(v) ? BD.waitOk : I.badEmail; });

    var BW = wizard(bk, {
      payStep: 6,
      onShow: function (i) { if (i === 1) paintElig(); if (i === 2) paintClin(); paintSummary(); },
      check: function (i) {
        var s = $('[data-step="' + i + '"]', f);
        if (i === 0) { var ok = !!svc(); $('[data-err="svc"]', bk).textContent = ok ? '' : BD.chooseSvc; return ok; }
        if (i === 1) return paintElig();
        if (i === 2) { var ok2 = !!state.slot; $('[data-err="slot"]', bk).textContent = ok2 ? '' : BD.chooseSlot; return ok2; }
        if (i === 3) {
          if (!validate(s)) return false;
          if (!$('[data-minor]', bk).hidden && !f.guardian.checked) { toast(esc(BD.guardianReq)); f.guardian.focus(); return false; }
          if (!/^\d{6}$/.test(f.code.value.trim())) { $('[data-err="code"]', bk).textContent = BD.codeBad; f.code.focus(); return false; }
          return true;
        }
        if (i === 4) {
          var flagged = $$('input[name=rf]:checked', f).length > 0;
          if (flagged) { $('[data-redflag]', bk).focus && $('[data-redflag]', bk).scrollIntoView({ block: 'center' }); return false; }
          if (!f.rfnone.checked) { $('[data-err="rf"]', bk).textContent = BD.rfReq; return false; }
          $('[data-err="rf"]', bk).textContent = '';
          return validate(s);
        }
        if (i === 5) { var all = $$('input[name=consent]', f).every(function (x) { return x.checked; }); $('[data-err="consent"]', bk).textContent = all ? '' : BD.consentReq; return all; }
        return true;
      },
      onPaid: function () {
        var s = svc(), id = ref('APT'), pr = BD.pr.filter(function (p) { return p.id === state.slot.pid; })[0];
        var appt = { id: id, svc: s.dataset.label, mode: mode(), when: state.slot.dt.toISOString(), clin: pr.name, clinName: pr.title, fee: Number(s.dataset.fee), dur: s.dataset.dur };
        var list = store.get('appts', []); list.unshift(appt); store.set('appts', list);
        send('booking', Object.assign({ name: f.name.value, email: f.email.value, phone: f.phone.value, country: f.country.value, payment: (($('input[name=paymethod]:checked', f) || {}).value) }, appt));
        var rem = $$('input[name=remind]:checked', f).map(function (x) { return x.parentNode.textContent.trim(); }).join(', ');
        $('[data-confirm-kv]', bk).innerHTML = '<div><dt>' + esc(BD.ref) + '</dt><dd dir="ltr">' + id + '</dd></div><div><dt>' + esc(BD.service) + '</dt><dd>' + esc(appt.svc) + '</dd></div><div><dt>' + esc(BD.clinician) + '</dt><dd>' + esc(appt.clin) + '</dd></div><div><dt>' + esc(BD.when) + '</dt><dd>' + fmtD(state.slot.dt) + ', ' + fmtT(state.slot.dt, userTz) + '</dd></div><div><dt>' + esc(BD.reminders) + '</dt><dd>' + esc(rem || '—') + '</dd></div><div><dt>' + esc(BD.invoice) + '</dt><dd dir="ltr">INV-' + id.slice(4) + '</dd></div><div class="total"><dt>' + esc(BD.fee) + '</dt><dd>' + money(appt.fee * 1.15) + '</dd></div>';
      }
    });
    // preselect from hash or the homepage finder
    var pre = store.sget('finder'), h = location.hash.slice(1);
    if (pre) { f.country.value = pre.country; f.plang.value = pre.lang; if (pre.clin) state.clin = pre.clin; store.sset('finder', null); }
    if (h.indexOf('svc-') === 0) { f.mode.value = 'inperson'; $$('[data-mode-list]', bk).forEach(function (l) { l.hidden = l.dataset.modeList !== 'inperson'; }); var r = $('input[value="svc:' + h.slice(4) + '"]', f); if (r) r.checked = true; else { f.mode.value = 'online'; $$('[data-mode-list]', bk).forEach(function (l) { l.hidden = l.dataset.modeList !== 'online'; }); var c2 = $('input[value="cat:' + (h.slice(4) === 'hijama-suitability' ? 'hijama' : 'general') + '"]', f); if (c2) c2.checked = true; } }
    else if (h.indexOf('clin-') === 0) { state.clin = h.slice(5); }
    else if (h) { var r2 = $('input[value="cat:' + h + '"]', f); if (r2) r2.checked = true; }
    if (pre && pre.cat) { var r3 = $('input[value="cat:' + pre.cat + '"]', f); if (r3) r3.checked = true; }
    BW.go(0);
  }

  /* ---------------------------------------------------------- patient portal */
  var up = $('[data-upcoming]');
  if (up) {
    var paintAppts = function () {
      var list = store.get('appts', []);
      $('[data-none]', up).hidden = list.length > 0;
      $$('.appt', up).forEach(function (x) { x.remove(); });
      list.forEach(function (a) {
        var d = new Date(a.when), el = document.createElement('div'); el.className = 'appt';
        el.innerHTML = '<div class="date"><span class="small">' + d.toLocaleDateString(NUM, { month: 'short' }) + '</span><b>' + d.getDate() + '</b></div>' +
          '<div><b>' + esc(a.svc) + '</b><div class="small muted">' + esc(a.clin) + '. ' + d.toLocaleTimeString(NUM, { hour: '2-digit', minute: '2-digit' }) + ', ' + a.dur + (LANG === 'en' ? ' min' : ' دقيقة') + '</div><div class="small muted" dir="ltr">' + a.id + '</div></div>' +
          '<div class="row"><a class="btn btn-primary btn-sm" href="' + ROOT + 'online-consultation/room.html">' + (LANG === 'en' ? 'Join' : 'انضم') + '</a><a class="btn btn-ghost btn-sm" href="' + ROOT + 'appointments/book.html">' + (LANG === 'en' ? 'Reschedule' : 'تغيير الموعد') + '</a><button class="link-btn" type="button" data-cancel="' + a.id + '">' + (LANG === 'en' ? 'Cancel' : 'إلغاء') + '</button></div>';
        up.appendChild(el);
      });
    };
    up.addEventListener('click', function (e) {
      var b = e.target.closest('[data-cancel]'); if (!b) return;
      if (b.dataset.sure) { store.set('appts', store.get('appts', []).filter(function (a) { return a.id !== b.dataset.cancel; })); toast(LANG === 'en' ? 'Appointment cancelled. Free cancellations are refunded in full.' : 'أُلغي الموعد، ويُسترد المبلغ كاملًا عند الإلغاء المجاني.'); paintAppts(); }
      else { b.dataset.sure = '1'; b.textContent = LANG === 'en' ? 'Tap again to confirm' : 'اضغط مجددًا للتأكيد'; }
    });
    paintAppts();
  }
  var mf = $('[data-msg-form]');
  if (mf) mf.addEventListener('submit', function (e) {
    e.preventDefault(); var i = $('input', mf); if (!i.value.trim()) return;
    var d = document.createElement('div'); d.className = 'msg me'; d.textContent = i.value; $('[data-msgs]').appendChild(d); i.value = '';
  });
  var du = $('[data-doc-upload]');
  if (du) du.addEventListener('change', function () {
    Array.prototype.forEach.call(du.files, function (file) {
      var tr = document.createElement('tr'); tr.innerHTML = '<td>' + esc(file.name) + '</td><td>' + (LANG === 'en' ? 'You' : 'أنت') + '</td><td>' + new Date().toLocaleDateString(NUM) + '</td>'; $('[data-docs]').appendChild(tr);
    });
  });

  /* ---------------------------------------------------------- consultation room */
  var room = $('[data-room]');
  if (room) {
    var stage = function (n) { $$('[data-room-stage]', room).forEach(function (s) { s.hidden = s.dataset.roomStage !== n; }); var h = $('[data-room-stage="' + n + '"] h1', room); if (h) { h.setAttribute('tabindex', '-1'); h.focus(); } };
    var goBtn = $('[data-room-go="wait"]', room), consent = $('[data-room-consent]', room), checksDone = 0;
    ['cam', 'mic', 'net'].forEach(function (k, i) {
      setTimeout(function () {
        $('[data-chk="' + k + '"]', room).classList.add('ok');
        $('[data-chk-text="' + k + '"]', room).textContent = LANG === 'en' ? 'Ready' : 'جاهز';
        checksDone++; goBtn.disabled = !(checksDone === 3 && consent.checked);
      }, 600 + i * 500);
    });
    consent.addEventListener('change', function () { goBtn.disabled = !(checksDone === 3 && consent.checked); });
    var timer, secs = 0;
    $$('[data-room-go]', room).forEach(function (b) {
      b.addEventListener('click', function () {
        var n = b.dataset.roomGo; stage(n);
        if (n === 'call') { secs = 0; clearInterval(timer); timer = setInterval(function () { secs++; $('[data-timer]', room).textContent = String(Math.floor(secs / 60)).padStart(2, '0') + ':' + String(secs % 60).padStart(2, '0'); }, 1000); }
        if (n === 'end') clearInterval(timer);
        if (n === 'wait') setTimeout(function () { var s = $('[data-wait-status]', room); if (s) s.textContent = LANG === 'en' ? 'Your clinician is ready for you.' : 'طبيبك جاهز لاستقبالك.'; var j = $('[data-room-go="call"]', room); if (j) j.hidden = false; }, 3500);
      });
    });
    $$('[data-toggle-btn]', room).forEach(function (b) {
      b.addEventListener('click', function () { var on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', String(on)); if (b.hasAttribute('data-cam')) $('[data-self]', room).textContent = on ? (LANG === 'en' ? 'Camera off' : 'الكاميرا متوقفة') : (LANG === 'en' ? 'You' : 'أنت'); });
    });
    window.addEventListener('offline', function () { $('[data-drop]', room).hidden = false; });
    window.addEventListener('online', function () { $('[data-drop]', room).hidden = true; });
    $('[data-rejoin]', room).addEventListener('click', function () { $('[data-drop]', room).hidden = true; });
    var tabsR = $$('.room [data-tab]');
    tabsR.forEach(function (t) { t.addEventListener('click', function () { tabsR.forEach(function (x) { x.setAttribute('aria-selected', String(x === t)); }); $$('[data-panel]', room).forEach(function (p) { p.hidden = p.dataset.panel !== t.dataset.tab; }); }); });
    $('[data-chat-form]', room).addEventListener('submit', function (e) { e.preventDefault(); var i = $('input', e.target); if (!i.value.trim()) return; var d = document.createElement('div'); d.className = 'msg me'; d.style.cssText = 'background:#4E5A2E;border-color:#4E5A2E;color:#fff'; d.textContent = i.value; $('[data-chat-log]', room).appendChild(d); i.value = ''; });
    $('[data-room-file]', room).addEventListener('change', function (e) { Array.prototype.forEach.call(e.target.files, function (file) { var li = document.createElement('li'); li.textContent = file.name + (LANG === 'en' ? ' — shared securely' : ' — شُورك بأمان'); $('[data-room-files]', room).appendChild(li); }); });
    $$('[data-rate]', room).forEach(function (b) { b.addEventListener('click', function () { $$('[data-rate]', room).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); x.style.background = x === b ? '#C9A44F' : '#2A2F20'; }); $('[data-feedback-msg]', room).textContent = LANG === 'en' ? 'Thank you for your feedback.' : 'شكرًا على ملاحظاتك.'; }); });
  }

  /* ---------------------------------------------------------- clinician audit log on intake open */
  var clinApp = $('[data-tabs-app]');
  if (clinApp && $('[data-audit]')) clinApp.addEventListener('tab', function (e) {
    if (e.detail !== 'intake' && e.detail !== 'encounter') return;
    var tr = document.createElement('tr'); var now = new Date();
    tr.innerHTML = '<td>' + (LANG === 'en' ? 'You' : 'أنت') + '</td><td>' + (e.detail === 'intake' ? (LANG === 'en' ? 'Viewed intake' : 'اطّلع على النموذج') : (LANG === 'en' ? 'Opened encounter' : 'فتح المقابلة')) + '</td><td dir="ltr">PR-0001</td><td>' + (LANG === 'en' ? 'Consultation' : 'استشارة') + '</td><td dir="ltr">' + now.toTimeString().slice(0, 5) + '</td>';
    $('[data-audit]').prepend(tr);
  });

  /* ---------------------------------------------------------- admin roles */
  var adm = $('[data-admin]');
  if (adm) {
    var AI = json('admin-i18n') || {};
    var role = function (b) {
      var mods = b.dataset.mods.split(',');
      $$('.role-switch [data-role]', adm).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
      $$('[data-module]', adm).forEach(function (m) {
        var ok = mods.indexOf(m.dataset.module) >= 0 || (m.dataset.module === 'clinical' && false);
        m.classList.toggle('locked', !ok); $('[data-lock]', m).hidden = ok; $('[data-state]', m).textContent = ok ? AI.open : AI.locked;
      });
    };
    $$('.role-switch [data-role]', adm).forEach(function (b) { b.addEventListener('click', function () { role(b); }); });
    role($('.role-switch [data-role]', adm));
  }

  /* ---------------------------------------------------------- courses */
  $$('[data-course]').forEach(function (card) {
    var slug = card.dataset.course, enrol = $('[data-enrol]', card), next = $('[data-lesson]', card), total = Number(enrol.dataset.lessons);
    var paintC = function () {
      var p = store.get('course.' + slug, null);
      enrol.hidden = p !== null; next.hidden = p === null || p >= total;
      var pct = p === null ? 0 : Math.round(p / total * 100);
      $('[data-progress]', card).style.width = pct + '%';
      $('[data-progress-text]', card).textContent = p === null ? (LANG === 'en' ? 'Not started' : 'لم تبدأ') : (p >= total ? (LANG === 'en' ? 'Completed' : 'مكتملة') : (LANG === 'en' ? p + ' of ' + total + ' lessons done' : 'أنجزت ' + p + ' من ' + total + ' دروس'));
    };
    enrol.addEventListener('click', function () { store.set('course.' + slug, 0); paintC(); });
    next.addEventListener('click', function () { store.set('course.' + slug, (store.get('course.' + slug, 0) || 0) + 1); paintC(); });
    paintC();
  });
  $$('[data-register]').forEach(function (b) { b.addEventListener('click', function () { b.textContent = LANG === 'en' ? 'You’re registered' : 'تم تسجيلك'; b.disabled = true; }); });

  /* ================================================================ motion + interaction */
  var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  body.classList.add('js');
  if (!REDUCED) body.classList.add('motion');

  /* images: shimmer until loaded, then fade in */
  $$('img.ph').forEach(function (img) {
    var done = function () { img.classList.add('loaded'); };
    if (img.complete && img.naturalWidth) done(); else { img.addEventListener('load', done); img.addEventListener('error', done); }
  });
  setTimeout(function () { $$('img.ph:not(.loaded)').forEach(function (i) { if (i.complete) i.classList.add('loaded'); }); }, 4000);

  /* header lifts on scroll */
  var mast = $('.mast'), toTop, lastY = -1;
  function onScroll() {
    var y = window.scrollY;
    if (y === lastY) return; lastY = y;
    if (mast) mast.classList.toggle('scrolled', y > 8);
    if (toTop) toTop.classList.toggle('show', y > 700);
    if (bar) { var h = document.documentElement.scrollHeight - window.innerHeight; bar.style.setProperty('--p', h > 0 ? Math.min(1, y / h).toFixed(4) : 0); }
  }

  /* mega menu links cascade */
  $$('.mega').forEach(function (m) { $$('.mega-links a', m).forEach(function (a, i) { a.style.setProperty('--i', i); }); });

  /* scroll reveal */
  if (!REDUCED && 'IntersectionObserver' in window) {
    var RV = ['main section h2', 'main .sec-head', '.index a', '.spec', '.product', '.article', '.topic-card', '.card', '.cat', '.study-row', '.event-row',
              '.help-grid > a', '.aside-card', '.recipes-grid > a', '.faq details', '.prose > h2', '.prose > .alert', '.study-kv', '.ledger', '.panel', '.steps li', '.stat', '.recent a'];
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    $$(RV.join(',')).forEach(function (el) {
      if (el.closest('.mega, .drawer, .hero, .hub-head, [hidden]')) return;
      var sib = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty('--d', Math.min(sib, 6));
      el.classList.add('rv'); io.observe(el);
    });
  }

  /* reading progress on long reads */
  var bar = null, prose = $('.prose');
  if (prose && document.documentElement.scrollHeight > window.innerHeight * 2.2) {
    var pg = document.createElement('div'); pg.className = 'progress'; pg.setAttribute('aria-hidden', 'true');
    pg.innerHTML = '<span></span>'; body.appendChild(pg); bar = pg;
  }

  /* back to top */
  toTop = document.createElement('button');
  toTop.type = 'button'; toTop.className = 'to-top';
  toTop.setAttribute('aria-label', LANG === 'en' ? 'Back to top' : 'العودة إلى الأعلى');
  toTop.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: REDUCED ? 'auto' : 'smooth' }); var h = $('h1'); if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); } });
  body.appendChild(toTop);
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* WhatsApp contact: appears only when PMC_CONFIG.whatsapp is set (international format, digits only) */
  if (CFG.whatsapp) {
    var wa = document.createElement('a');
    wa.className = 'wa-btn'; wa.target = '_blank'; wa.rel = 'noopener';
    wa.href = 'https://wa.me/' + String(CFG.whatsapp).replace(/\D/g, '') + '?text=' + encodeURIComponent(LANG === 'en' ? 'Hello, I have a question about ' : 'السلام عليكم، لدي سؤال عن ') + encodeURIComponent(document.title);
    wa.setAttribute('aria-label', LANG === 'en' ? 'Chat with us on WhatsApp' : 'تحدث معنا عبر واتساب');
    wa.innerHTML = '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3Z"/></svg>';
    body.appendChild(wa);
  }

  /* "/" or Ctrl/Cmd+K opens search */
  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable) return;
    if (e.key === '/' || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) {
      var tg = $('[data-search-toggle]'); if (!tg) return;
      e.preventDefault(); if (tg.getAttribute('aria-expanded') !== 'true') tg.click();
      setTimeout(function () { var q = $('#q-top'); if (q) q.focus(); }, 30);
    }
  });

  /* share: native sheet where available, else copy link */
  $$('[data-share-native]').forEach(function (b) {
    if (!navigator.share) { b.hidden = true; return; }
    b.addEventListener('click', function () { navigator.share({ title: document.title, url: b.dataset.url || location.href }).catch(function () {}); });
  });
  function copyText(text, btn) {
    var ok = function () {
      toast(esc(LANG === 'en' ? 'Copied to clipboard' : 'تم النسخ'));
      if (btn) { var o = btn.innerHTML; btn.innerHTML = '<span class="tick">✓</span> ' + esc(LANG === 'en' ? 'Copied' : 'تم النسخ'); setTimeout(function () { btn.innerHTML = o; }, 1800); }
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, function () { fallback(); });
    else fallback();
    function fallback() { var t = document.createElement('textarea'); t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0'; body.appendChild(t); t.select(); try { document.execCommand('copy'); ok(); } catch (e) {} body.removeChild(t); }
  }
  $$('[data-copy-link]').forEach(function (b) { b.addEventListener('click', function () { copyText(b.dataset.url || location.href, b); }); });
  $$('[data-copy]').forEach(function (b) { b.addEventListener('click', function () { copyText(b.dataset.copy, b); }); });
  $$('[data-print]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });

  /* Hijri date beside Gregorian */
  $$('[data-hijri]').forEach(function (el) {
    try {
      var d = new Date(el.dataset.hijri + 'T12:00:00');
      var g = new Intl.DateTimeFormat(LANG === 'en' ? 'en-GB' : 'ar-SA-u-ca-gregory-nu-latn', { day: 'numeric', month: 'long', year: 'numeric' }).format(d);
      var h = new Intl.DateTimeFormat((LANG === 'en' ? 'en' : 'ar') + '-SA-u-ca-islamic-umalqura-nu-latn', { day: 'numeric', month: 'long', year: 'numeric' }).format(d);
      el.textContent = g + ' · ' + h;
    } catch (e) {}
  });

  /* recently viewed products */
  var RKEY = 'recent.' + LANG, me = json('recent-self');
  var recent = store.get(RKEY, []);
  if (me) { recent = [me].concat(recent.filter(function (r) { return r.slug !== me.slug; })).slice(0, 8); store.set(RKEY, recent); }
  $$('[data-recent]').forEach(function (box) {
    var list = recent.filter(function (r) { return !me || r.slug !== me.slug; }).slice(0, 6);
    if (!list.length) return;
    $('[data-recent-list]', box).innerHTML = list.map(function (r) {
      return '<a href="' + ROOT + 'shop/' + encodeURIComponent(r.slug) + '.html"><span class="art">' + (r.img ? '<img src="' + ASSETS + 'img/p-' + encodeURIComponent(r.slug) + '.jpg" alt="" loading="lazy">' : '') + '</span><b>' + esc(r.name) + '</b><span>' + esc(r.price) + '</span></a>';
    }).join('');
    box.hidden = false;
  });

  /* sticky buy bar on phones, once the main button scrolls away */
  var sticky = $('[data-sticky-buy]'), mainBuy = $('[data-add][data-add-qty]');
  if (sticky && mainBuy) {
    body.appendChild(sticky); body.classList.add('has-sticky');
    var paintSticky = function () { sticky.classList.toggle('show', mainBuy.getBoundingClientRect().bottom < 0); };
    window.addEventListener('scroll', paintSticky, { passive: true }); paintSticky();
  }

  /* tables: label each cell with its column header so phones can show cards */
  $$('.table').forEach(function (t) {
    var heads = $$('thead th', t).map(function (th) { return th.textContent.trim(); });
    if (heads.length < 3) return;
    t.classList.add('stack');
    $$('tbody tr', t).forEach(function (tr) { Array.prototype.forEach.call(tr.children, function (c, i) { if (heads[i]) c.setAttribute('data-label', heads[i]); }); });
  });
})();
