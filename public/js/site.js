(function () {
  var body = document.body;
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('main-nav');

  function closeNav() {
    body.classList.remove('nav-open');
    if (toggle) { toggle.setAttribute('aria-expanded', 'false'); toggle.setAttribute('aria-label', 'Open menu'); }
  }

  // ---------- Mobile menu
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = body.classList.toggle('nav-open');
      if (open) {
        // drop the menu just below the header, wherever the header is on screen
        var hdr = document.querySelector('.site-header');
        if (hdr) nav.style.top = Math.max(0, hdr.getBoundingClientRect().bottom) + 'px';
      }
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeNav(); });
  }

  // ---------- Home page photo: a different one each week (cycles through 5)
  (function () {
    var el = document.getElementById('hero-art');
    if (!el) return;
    var pics = [['hero-1.jpg', '72% center'], ['hero-2.jpg', '60% center'], ['hero-3.jpg', '65% center'],
                ['hero-4.jpg', '80% center'], ['hero-5.jpg', '60% center']];
    var d = new Date(), week = Math.floor((d - new Date(d.getFullYear(), 0, 1)) / 604800000);
    var p = pics[week % pics.length];
    el.style.backgroundImage = 'url("/images/' + p[0] + '")';
    el.style.backgroundPosition = p[1];
  })();

  // ---------- Holiday decorations: Dec 1 - Jan 6 (gone from Jan 7)
  (function () {
    var now = new Date(), m = now.getMonth(), day = now.getDate();
    var season = m === 11 || (m === 0 && day < 7);
    if (!season) { body.classList.add('holiday-off'); return; }

    // Countdown: to Christmas, then to New Year, then "Happy New Year"
    var box = document.getElementById('countdown');
    var title = document.getElementById('hb-title');
    var label = document.getElementById('cd-label');
    function pad(n) { return n < 10 ? '0' + n : '' + n; }
    function tick() {
      var t = new Date(), y = t.getFullYear(), target, text;
      if (t.getMonth() === 0) {                       // Jan 1 - 6
        if (title) title.textContent = 'Happy New Year ' + y + '!';
        if (box) box.hidden = true;
        return;
      }
      var xmas = new Date(y, 11, 25), nye = new Date(y + 1, 0, 1);
      if (t < xmas) { target = xmas; text = 'Christmas in'; if (title) title.textContent = 'Merry Christmas & Happy New Year'; }
      else {
        target = nye; text = 'New Year in';
        if (title) title.textContent = (t.getDate() <= 26 ? 'Merry Christmas!' : 'Happy New Year ' + (y + 1) + ' is almost here!');
      }
      var ms = target - t, sec = Math.floor(ms / 1000);
      if (!box) return;
      box.hidden = false;
      label.textContent = text;
      document.getElementById('cd-d').textContent = Math.floor(sec / 86400);
      document.getElementById('cd-h').textContent = pad(Math.floor(sec % 86400 / 3600));
      document.getElementById('cd-m').textContent = pad(Math.floor(sec % 3600 / 60));
      document.getElementById('cd-s').textContent = pad(sec % 60);
    }
    if (box || title) { tick(); setInterval(tick, 1000); }

    // Gentle snowfall over the top photo
    var cv = document.getElementById('snowfall');
    if (!cv || !cv.getContext || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var ctx = cv.getContext('2d'), flakes = [], W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    function size() {
      W = cv.offsetWidth; H = cv.offsetHeight;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var want = Math.round(W * H / 9000);
      while (flakes.length < want) flakes.push(make(true));
      flakes.length = Math.min(flakes.length, want);
    }
    function make(anyY) {
      return { x: Math.random() * W, y: anyY ? Math.random() * H : -5, r: 1 + Math.random() * 2.6,
               s: 0.3 + Math.random() * 0.9, w: Math.random() * Math.PI * 2, o: 0.5 + Math.random() * 0.5 };
    }
    var visible = true;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(cv);
    function frame() {
      if (visible && !document.hidden) {
        ctx.clearRect(0, 0, W, H);
        for (var i = 0; i < flakes.length; i++) {
          var f = flakes[i];
          f.y += f.s; f.w += 0.01; f.x += Math.sin(f.w) * 0.4;
          if (f.y > H + 5) flakes[i] = make(false);
          ctx.globalAlpha = f.o; ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2); ctx.fillStyle = '#fff'; ctx.fill();
        }
      }
      requestAnimationFrame(frame);
    }
    size(); window.addEventListener('resize', size); requestAnimationFrame(frame);
  })();

  // ---------- Footer year
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  // ---------- Reveal on scroll + count-up numbers
  var hasIO = 'IntersectionObserver' in window;
  var reveals = document.querySelectorAll('.reveal');
  if (hasIO) {
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); rio.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -10% 0px' });
    reveals.forEach(function (el) { rio.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }

  var counters = document.querySelectorAll('[data-count]');
  counters.forEach(function (el) {
    if (el.dataset.years) el.dataset.count = new Date().getFullYear() - 1993;
    el.textContent = el.dataset.count + (el.dataset.suffix || '');
  });
  function countUp(el) {
    var end = parseInt(el.dataset.count, 10), start = el.dataset.plain ? end - 40 : 0;
    var suffix = el.dataset.suffix || '', t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(start + (end - start) * eased) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (hasIO && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { countUp(en.target); cio.unobserve(en.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { cio.observe(el); });
  }

  // ---------- Highlight current section in the menu (home page)
  var links = document.querySelectorAll('.main-nav a[href^="#"]:not(.nav-call)');
  if (hasIO && links.length) {
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var nio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && map[en.target.id]) {
          links.forEach(function (a) { a.classList.remove('active'); });
          map[en.target.id].classList.add('active');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) nio.observe(s); });
  }

  // ---------- Channel finder
  var data = window.MIELE_CHANNELS;
  var townSelect = document.getElementById('town-select');
  var out = document.getElementById('finder-out');
  var LABEL = { strong: 'Strong', good: 'Good', fringe: 'Possible', weak: 'Unlikely' };
  var arrow = '<svg class="arrow" viewBox="0 0 40 40" aria-hidden="true"><path d="M20 3 29 33 20 27 11 33z"/></svg>';

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function renderTown(slug) {
    if (!data || !out) return;
    var t = data[slug];
    if (!t) { out.innerHTML = ''; return; }
    var good = t.rows.filter(function (r) { return r.rating === 'strong' || r.rating === 'good'; })
      .reduce(function (n, r) { return n + 1 + (r.subs ? r.subs.length : 0); }, 0);
    var html = '<div class="finder-summary">';
    ['Toronto', 'Hamilton', 'Niagara', 'Buffalo'].forEach(function (reg) {
      var s = t.summary[reg];
      html += '<div class="dir-card"><b>' + reg + '</b>' +
        arrow.replace('class="arrow"', 'class="arrow" style="transform:rotate(' + s.deg + 'deg)"') +
        '<small>point ' + s.dir + ' · ~' + s.km + ' km</small></div>';
    });
    html += '</div><p class="ch-total"><strong>' + good + '</strong> channels with a good or strong signal in ' + esc(t.name) + ' <small>(counting sub-channels like 2.2 and 7.3)</small></p><div class="ch-cols"><div>';
    ['Toronto', 'Hamilton', 'Niagara', 'Buffalo'].forEach(function (reg) {
      if (reg === 'Buffalo') html += '</div><div>';
      var rows = t.rows.filter(function (r) { return r.region === reg; });
      html += '<div class="ch-group"><h3>' + reg + '</h3><ul class="ch-list">';
      rows.forEach(function (r) {
        html += '<li><span class="ch-num">' + r.ch + '</span><span class="ch-net"><a href="' + esc(r.url) + '" target="_blank" rel="noopener" title="What&#39;s on ' + esc(r.net) + '">' + esc(r.net) + '</a>' +
          '<small>' + r.call + ' · ' + r.km + ' km ' + r.dir + '</small></span><span class="pill ' + r.rating + '">' + LABEL[r.rating] + '</span>' +
          (r.subs && r.subs.length ? '<ul class="ch-subs">' + r.subs.map(function (x) { return '<li><a href="' + esc(x.url) + '" target="_blank" rel="noopener" title="What&#39;s on ' + esc(x.net) + '"><b>' + x.ch + '</b> ' + esc(x.net) + '</a></li>'; }).join('') + '</ul>' : '') +
          '</li>';
      });
      html += '</ul></div>';
    });
    html += '</div></div><p style="margin:14px 0 0"><a href="/areas/' + slug + '.html">More about antenna TV in ' + esc(t.name) + ' &rarr;</a></p>';
    out.innerHTML = html;
  }
  if (townSelect) {
    townSelect.addEventListener('change', function () {
      renderTown(townSelect.value);
      var ft = document.getElementById('f-town');
      if (ft && townSelect.value) ft.value = townSelect.value;
    });
    renderTown(townSelect.value);
  }

  // ---------- Savings calculator
  var bill = document.getElementById('bill');
  if (bill) {
    var fmt = function (n) { return '$' + n.toLocaleString('en-CA'); };
    var calc = function () {
      var m = parseInt(bill.value, 10);
      document.getElementById('bill-out').textContent = fmt(m);
      document.getElementById('r1').textContent = fmt(m * 12);
      document.getElementById('r5').textContent = fmt(m * 60);
      document.getElementById('r10').textContent = fmt(m * 120);
    };
    bill.addEventListener('input', calc);
    calc();
  }

  // ---------- Gallery lightbox
  var grid = document.getElementById('gallery-grid');
  var lb = document.getElementById('lightbox');
  if (grid && lb) {
    var lbImg = lb.querySelector('img');
    var closeLb = function () { lb.classList.remove('open'); lbImg.src = ''; };
    grid.addEventListener('click', function (e) {
      var b = e.target.closest('button');
      if (!b) return;
      lbImg.src = b.dataset.full;
      lbImg.alt = b.querySelector('img').alt;
      lb.classList.add('open');
      lb.querySelector('button').focus();
    });
    lb.addEventListener('click', function (e) { if (e.target !== lbImg) closeLb(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeLb(); });
  }

  // ---------- Buttons that pre-pick a service in the quote form
  document.querySelectorAll('[data-service]').forEach(function (a) {
    a.addEventListener('click', function () {
      var sel = document.getElementById('f-service');
      if (!sel) return;
      for (var i = 0; i < sel.options.length; i++) {
        if (sel.options[i].text === a.dataset.service) { sel.selectedIndex = i; break; }
      }
    });
  });

  // ---------- Quote form
  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('form-status');
  var ts = document.getElementById('f-ts');
  var photos = document.getElementById('f-photos');
  var thumbs = document.getElementById('thumbs');
  var MAX_FILES = 3, MAX_SIZE = 8 * 1024 * 1024;
  if (ts) ts.value = Math.floor(Date.now() / 1000);

  function show(msg, ok) { status.textContent = msg; status.className = 'form-status ' + (ok ? 'ok' : 'err'); }

  if (location.search.indexOf('sent=1') > -1) show('Thank you! Your request has been sent. We will get back to you soon.', true);
  if (location.search.indexOf('sent=0') > -1) show('Sorry, your request could not be sent. Please call us at 905-684-1900.', false);

  if (photos && thumbs) {
    photos.addEventListener('change', function () {
      thumbs.innerHTML = '';
      Array.prototype.slice.call(photos.files, 0, MAX_FILES).forEach(function (f) {
        if (!/^image\//.test(f.type)) return;
        var img = document.createElement('img');
        img.alt = '';
        img.src = URL.createObjectURL(f);
        thumbs.appendChild(img);
      });
      if (photos.files.length > MAX_FILES) show('Only the first ' + MAX_FILES + ' photos will be sent.', false);
      else status.className = 'form-status';
    });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var el = form.elements;
    var name = el['name'].value.trim(), email = el['email'].value.trim(), phone = el['phone'].value.trim();
    if (!name || !email || !phone) { show('Please fill in your name, telephone and email.', false); return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { show('Please enter a valid email address.', false); return; }

    var fd = new FormData(form);
    if (photos && photos.files.length) {
      fd.delete('photos[]');
      var files = Array.prototype.slice.call(photos.files, 0, MAX_FILES);
      for (var i = 0; i < files.length; i++) {
        if (files[i].size > MAX_SIZE) { show('"' + files[i].name + '" is larger than 8 MB. Please choose a smaller photo.', false); return; }
        fd.append('photos[]', files[i]);
      }
    }

    var btn = form.querySelector('button[type="submit"]');
    btn.disabled = true;
    show(photos && photos.files.length ? 'Sending (uploading photos)...' : 'Sending...', true);

    fetch(form.action, { method: 'POST', body: fd, headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (res.ok) { show('Thank you! Your request has been sent. We will get back to you soon.', true); form.reset(); if (thumbs) thumbs.innerHTML = ''; }
        else show(res.error || 'Sorry, something went wrong. Please call us at 905-684-1900.', false);
      })
      .catch(function () { show('Sorry, something went wrong. Please call us at 905-684-1900.', false); })
      .then(function () { btn.disabled = false; if (ts) ts.value = Math.floor(Date.now() / 1000); });
  });
})();
