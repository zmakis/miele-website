(function () {
  var modal = document.getElementById('item-modal');
  if (!modal) return;
  var $ = function (id) { return document.getElementById(id); };
  var form = $('reserve-form'), status = $('m-status'), current = null;
  var fee = window.SHOP_DELIVERY_FEE || 0;
  var money = function (n) { return '$' + (n % 1 ? n.toFixed(2) : n.toLocaleString('en-CA')); };

  function total() {
    if (!current) return;
    var q = Math.max(1, parseInt($('m-qty').value, 10) || 1);
    var deliv = form.elements['method'].value === 'delivery';
    $('m-addr-wrap').hidden = !deliv;
    $('m-total').textContent = money(current.price * q + (deliv ? fee : 0));
  }

  function open(data) {
    current = data;
    $('m-title').textContent = data.title;
    $('m-price').textContent = data.priceText;
    $('m-meta').textContent = data.condition + (data.status === 'reserved' ? ' · currently reserved, you can still ask' : '');
    $('m-notes').textContent = data.notes || '';
    $('m-desc').textContent = data.description || '';
    var g = $('m-gallery'); g.innerHTML = '';
    data.photos.forEach(function (p) { var i = document.createElement('img'); i.src = '/shop-photos/' + p; i.alt = data.title; g.appendChild(i); });
    g.hidden = !data.photos.length;
    $('m-item').value = data.id;
    $('m-ts').value = Math.floor(Date.now() / 1000);
    $('m-qty').max = Math.max(1, data.qty || 1);
    $('m-qty').value = 1;
    $('m-deliv-opt').hidden = !data.delivery;
    $('m-deliv-text').textContent = '+' + (window.SHOP_DELIVERY_FEE_TEXT || '');
    form.elements['method'].value = data.delivery ? 'delivery' : 'pickup';
    status.className = 'form-status'; status.textContent = '';
    form.hidden = false;
    total();
    modal.classList.add('open');
    document.body.style.overflow = 'hidden';
    if (history.replaceState) history.replaceState(null, '', '#item-' + data.id);
  }
  function close() {
    modal.classList.remove('open');
    document.body.style.overflow = '';
    if (history.replaceState) history.replaceState(null, '', location.pathname);
  }

  function dataFor(id) {
    var card = document.getElementById('item-' + id);
    var s = card && card.querySelector('.item-data');
    return s ? JSON.parse(s.textContent) : null;
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-open]');
    if (b) { var d = dataFor(b.dataset.open); if (d) open(d); }
  });
  modal.querySelector('.modal-close').addEventListener('click', close);
  modal.addEventListener('click', function (e) { if (e.target === modal) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  form.addEventListener('change', total);
  $('m-qty').addEventListener('input', total);

  // Category filter
  var filters = document.querySelectorAll('.shop-filters button');
  filters.forEach(function (f) {
    f.addEventListener('click', function () {
      filters.forEach(function (x) { x.classList.toggle('on', x === f); });
      document.querySelectorAll('.shop-card').forEach(function (c) {
        c.hidden = f.dataset.cat !== '' && c.dataset.cat !== f.dataset.cat;
      });
    });
  });

  // Open an item directly from a Kijiji / Facebook link (#item-xxxx)
  var m = location.hash.match(/^#item-([a-f0-9]+)$/);
  if (m) { var d0 = dataFor(m[1]); if (d0) open(d0); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var el = form.elements;
    if (!el['name'].value.trim() || !el['phone'].value.trim()) { status.className = 'form-status err'; status.textContent = 'Please enter your name and phone number.'; return; }
    if (el['method'].value === 'delivery' && !el['address'].value.trim()) { status.className = 'form-status err'; status.textContent = 'Please enter the delivery address.'; return; }
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true; status.className = 'form-status ok'; status.textContent = 'Sending...';
    fetch('/reserve.php', { method: 'POST', body: new FormData(form) })
      .then(function (r) { return r.json(); })
      .then(function (res) {
        if (res.ok) { status.className = 'form-status ok'; status.textContent = 'Reserved! We will call you shortly to confirm. Thank you!'; form.reset(); total(); }
        else { status.className = 'form-status err'; status.textContent = res.error; }
      })
      .catch(function () { status.className = 'form-status err'; status.textContent = 'Something went wrong. Please call 905-684-1900.'; })
      .then(function () { btn.disabled = false; });
  });
})();
