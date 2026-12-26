/* Villa Belvedere – Menü & Kontaktformular (ohne Cookies, ohne Tracking) */
(function () {
  'use strict';
  // Mobiles Menü
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (toggle && nav) {
    var close = function () { nav.classList.remove('is-open'); toggle.setAttribute('aria-expanded', 'false'); };
    toggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) { close(); toggle.focus(); }
    });
    window.matchMedia('(min-width: 1061px)').addEventListener('change', close);
  }

  // Kontaktformular per fetch senden (Fallback: normales POST ohne JS)
  var form = document.querySelector('[data-js-form]');
  if (form && window.fetch && window.FormData) {
    var status = form.querySelector('.form-status');
    var button = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      status.className = 'form-status';
      status.textContent = form.dataset.sending;
      button.disabled = true;
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          form.reset();
          status.className = 'form-status is-ok';
          status.textContent = form.dataset.ok;
        })
        .catch(function () {
          status.className = 'form-status is-err';
          status.textContent = form.dataset.err;
        })
        .then(function () { button.disabled = false; });
    });
  }

  // Kontaktformular: Thema aus dem Link vorwählen (?tema=olio|nuovo|storia|visita|stampa|altro)
  var topic = document.getElementById('f-topic');
  if (topic && window.URLSearchParams) {
    var t = new URLSearchParams(location.search).get('tema');
    var opt = t && topic.querySelector('option[value="' + t.replace(/[^a-z]/g, '') + '"]');
    if (opt) opt.selected = true;
  }

  // Thema „neues Öl“: Kästchen für die E-Mail-Nachricht zeigen (immer freiwillig), Nachricht wird freiwillig
  var news = document.querySelector('[data-news]');
  if (topic && news) {
    var newsBox = news.querySelector('input');
    var msg = document.getElementById('f-msg');
    var star = document.querySelector('[data-msg-star]');
    var sync = function () {
      var on = topic.value === 'nuovo';
      news.hidden = !on;
      if (!on) newsBox.checked = false;
      msg.required = !on;
      star.hidden = on;
    };
    topic.addEventListener('change', sync);
    topic.form.addEventListener('reset', function () { setTimeout(sync, 0); });
    window.addEventListener('pageshow', sync);
    sync();
  }

  // Datenschutz: Reichweitenmessung in diesem Browser ab- oder wieder einschalten (Eintrag „skipgc“ im localStorage)
  var gc = document.querySelector('[data-gc-toggle]');
  if (gc) {
    var gcState = document.querySelector('[data-gc-state]');
    var store = null;
    try { store = window.localStorage; } catch (e) { store = null; }
    if (store) {
      var gcSync = function () {
        var off = store.getItem('skipgc') === 't';
        gc.textContent = off ? gc.getAttribute('data-label-on') : gc.getAttribute('data-label-off');
        gcState.textContent = off ? gcState.getAttribute('data-off') : gcState.getAttribute('data-on');
      };
      gc.addEventListener('click', function () {
        if (store.getItem('skipgc') === 't') store.removeItem('skipgc'); else store.setItem('skipgc', 't');
        gcSync();
      });
      gc.hidden = false;
      gcSync();
    }
  }

  // Galerie: zunächst 6 Bilder, der Rest auf Knopfdruck (ohne JavaScript sind alle sichtbar)
  Array.prototype.forEach.call(document.querySelectorAll('.gallery[data-more]'), function (g) {
    var rest = Array.prototype.slice.call(g.children, 6);
    if (!rest.length) return;
    rest.forEach(function (f) { f.hidden = true; });
    var p = document.createElement('p');
    p.className = 'gallery-more';
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'btn btn--more';
    b.textContent = g.getAttribute('data-more');
    b.addEventListener('click', function () {
      rest.forEach(function (f) { f.hidden = false; });
      p.remove();
      rest[0].querySelector('a').focus({ preventScroll: true });
    });
    p.appendChild(b);
    g.parentNode.insertBefore(p, g.nextSibling);
  });

  // Rezensionen: lange Texte als Auszug mit „Weiterlesen“
  var MORE = { it: ['Continua a leggere', 'Mostra meno'], de: ['Weiterlesen', 'Weniger anzeigen'], en: ['Read more', 'Show less'] };
  var ml = MORE[(document.documentElement.lang || 'it').slice(0, 2)] || MORE.it;
  Array.prototype.forEach.call(document.querySelectorAll('.testimonial blockquote'), function (q, i) {
    q.classList.add('t-clamped');
    if (q.scrollHeight <= q.clientHeight + 8) { q.classList.remove('t-clamped'); return; }
    q.id = q.id || 'voce-' + (i + 1);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 't-more';
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-controls', q.id);
    btn.textContent = ml[0];
    btn.addEventListener('click', function () {
      var open = q.classList.toggle('t-clamped') === false;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? ml[1] : ml[0];
    });
    q.parentNode.insertBefore(btn, q.nextSibling);
  });

  // Bildvergrößerung (Lightbox) für Karten, Galerie und historische Bilder
  var LB_LABELS = {
    it: { close: 'Chiudi', prev: 'Immagine precedente', next: 'Immagine successiva', dialog: 'Immagine ingrandita' },
    de: { close: 'Schließen', prev: 'Vorheriges Bild', next: 'Nächstes Bild', dialog: 'Vergrößertes Bild' },
    en: { close: 'Close', prev: 'Previous image', next: 'Next image', dialog: 'Enlarged image' }
  };
  var lang = (document.documentElement.lang || 'it').slice(0, 2);
  var L = LB_LABELS[lang] || LB_LABELS.it;
  var links = Array.prototype.slice.call(document.querySelectorAll('.maps a, .gallery a'));
  if (links.length) {
    var box = document.createElement('div');
    box.className = 'lightbox';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.setAttribute('aria-label', L.dialog);
    box.hidden = true;
    box.innerHTML = '<button type="button" class="lb-btn lb-close" aria-label="' + L.close + '">&times;</button>' +
      '<button type="button" class="lb-btn lb-prev" aria-label="' + L.prev + '">&#8249;</button>' +
      '<figure class="lb-fig"><img class="lb-img" alt=""><figcaption class="lb-cap"></figcaption></figure>' +
      '<button type="button" class="lb-btn lb-next" aria-label="' + L.next + '">&#8250;</button>';
    document.body.appendChild(box);
    var imgEl = box.querySelector('.lb-img'), capEl = box.querySelector('.lb-cap');
    var group = [], idx = 0, lastFocus = null, startX = null;
    var setInert = function (on) {
      Array.prototype.forEach.call(document.querySelectorAll('body > header, body > main, body > footer, body > .skip'), function (el) {
        if (on) { el.setAttribute('inert', ''); el.setAttribute('aria-hidden', 'true'); }
        else { el.removeAttribute('inert'); el.removeAttribute('aria-hidden'); }
      });
    };
    var show = function (i) {
      idx = (i + group.length) % group.length;
      var a = group[idx], thumb = a.querySelector('img'), fig = a.closest('figure');
      var cap = fig && fig.querySelector('figcaption');
      imgEl.src = a.getAttribute('href');
      imgEl.alt = thumb ? thumb.alt : '';
      capEl.innerHTML = cap ? cap.innerHTML : '';
      box.classList.toggle('lb-single', group.length < 2);
    };
    var open = function (a) {
      var container = a.closest('.maps, .gallery');
      group = Array.prototype.slice.call(container.querySelectorAll('a'));
      lastFocus = a;
      show(group.indexOf(a));
      box.hidden = false;
      setInert(true);
      document.documentElement.classList.add('lb-open');
      box.querySelector('.lb-close').focus();
    };
    var close = function () {
      box.hidden = true;
      setInert(false);
      imgEl.removeAttribute('src');
      document.documentElement.classList.remove('lb-open');
      if (lastFocus) lastFocus.focus();
    };
    links.forEach(function (a) {
      a.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return; // neuer Tab bleibt möglich
        e.preventDefault();
        open(a);
      });
    });
    box.querySelector('.lb-close').addEventListener('click', close);
    box.querySelector('.lb-prev').addEventListener('click', function () { show(idx - 1); });
    box.querySelector('.lb-next').addEventListener('click', function () { show(idx + 1); });
    box.addEventListener('click', function (e) { if (e.target === box || e.target.classList.contains('lb-fig')) close(); });
    document.addEventListener('keydown', function (e) {
      if (box.hidden) return;
      if (e.key === 'Escape') { e.preventDefault(); close(); }
      else if (e.key === 'ArrowLeft') show(idx - 1);
      else if (e.key === 'ArrowRight') show(idx + 1);
      else if (e.key === 'Tab') { // Fokus im Dialog halten
        var f = Array.prototype.slice.call(box.querySelectorAll('button')).filter(function (b) { return b.offsetParent !== null; });
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    box.addEventListener('touchstart', function (e) { startX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', function (e) {
      if (startX === null) return;
      var dx = e.changedTouches[0].clientX - startX; startX = null;
      if (Math.abs(dx) > 50 && group.length > 1) show(idx + (dx < 0 ? 1 : -1));
    });
  }
})();
