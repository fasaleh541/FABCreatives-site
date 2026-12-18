(function () {
  var C = window.SITE_CONFIG || {};

  // Links from config
  document.querySelectorAll('[data-link]').forEach(function (a) {
    var key = a.getAttribute('data-link');
    if (C[key]) a.href = C[key];
  });

  function wa(text) {
    return 'https://wa.me/' + C.whatsapp + '?text=' + encodeURIComponent(text);
  }
  document.querySelectorAll('[data-wa]').forEach(function (a) {
    a.href = wa(a.getAttribute('data-wa'));
    a.target = '_blank';
    a.rel = 'noopener';
  });

  // Missing photo -> keep the labelled placeholder
  document.querySelectorAll('.ph img').forEach(function (img) {
    function fail() { img.remove(); }
    if (img.complete && img.naturalWidth === 0) fail();
    img.addEventListener('error', fail);
  });

  // Journal colour picker
  var journal = document.getElementById('journal');
  var colorName = document.getElementById('color-name');
  var orderBtn = document.getElementById('order-journal');
  document.querySelectorAll('.swatch').forEach(function (b) {
    b.addEventListener('click', function () {
      document.querySelectorAll('.swatch').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      b.setAttribute('aria-pressed', 'true');
      journal.style.setProperty('--j', b.dataset.hex);
      journal.style.setProperty('--ink', b.dataset.ink);
      colorName.textContent = b.dataset.name;
      orderBtn.href = wa('مرحبًا فاطمة، أود طلب دفتر بوصلة وأثر. اللون: ' + b.dataset.name + ' — العدد: … — الإمارة: …');
    });
  });

  // Book order buttons
  document.querySelectorAll('[data-book]').forEach(function (a) {
    a.href = wa('مرحبًا فاطمة، أود طلب كتاب «' + a.dataset.book + '».');
    a.target = '_blank';
    a.rel = 'noopener';
  });

  // Booking form -> email
  var form = document.getElementById('booking');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var f = new FormData(form);
    var body = [
      'الاسم: ' + f.get('name'),
      'الجهة: ' + (f.get('org') || '-'),
      'البريد: ' + f.get('email'),
      'الهاتف: ' + (f.get('phone') || '-'),
      'نوع الطلب: ' + f.get('type'),
      'التاريخ المتوقع: ' + (f.get('date') || '-'),
      '',
      f.get('idea')
    ].join('\n');
    window.location.href = 'mailto:' + C.email +
      '?subject=' + encodeURIComponent('طلب جديد من الموقع: ' + f.get('type')) +
      '&body=' + encodeURIComponent(body);
    document.getElementById('form-ok').hidden = false;
  });

  document.getElementById('year').textContent = new Date().getFullYear();
})();
