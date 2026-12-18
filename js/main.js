// Forms: send the filled form to WhatsApp (booking and contact) or by email (newsletter).
// The WhatsApp number and email are read from the contact links on the page,
// so changing them in the contact section changes them here too.
(function () {
  function contact(re) {
    var a = document.querySelector('a[href^="' + re + '"]');
    return a ? a.getAttribute('href') : '';
  }
  var wa = (contact('https://wa.me/').match(/wa\.me\/(\d+)/) || [])[1];
  var mail = contact('mailto:').replace(/^mailto:/, '').split('?')[0];

  function lines(form) {
    var out = [];
    form.querySelectorAll('label').forEach(function (l) {
      var f = l.querySelector('input,select,textarea');
      if (!f) return;
      var name = l.childNodes[0] && l.childNodes[0].textContent.trim();
      var v = (f.value || '').trim();
      if (v) out.push(name + ': ' + v);
    });
    return out;
  }

  document.querySelectorAll('form[data-wa-form]').forEach(function (form) {
    var btn = form.querySelector('button');
    function send(e) {
      e.preventDefault();
      var l = lines(form);
      if (!l.length) { var first = form.querySelector('input,textarea'); if (first) first.focus(); return; }
      var text = form.getAttribute('data-wa-form') + '\n\n' + l.join('\n');
      window.open('https://wa.me/' + wa + '?text=' + encodeURIComponent(text), '_blank', 'noopener');
    }
    form.addEventListener('submit', send);
    if (btn) btn.addEventListener('click', send);
  });

  document.querySelectorAll('form[data-mail-form]').forEach(function (form) {
    var btn = form.querySelector('button');
    function send(e) {
      e.preventDefault();
      var input = form.querySelector('input[type="email"]');
      if (!input || !input.value.trim()) { if (input) input.focus(); return; }
      window.location.href = 'mailto:' + mail + '?subject=' + encodeURIComponent(form.getAttribute('data-mail-form')) +
        '&body=' + encodeURIComponent('أرغب في الاشتراك برسالة من فاطمة.\nبريدي: ' + input.value.trim());
    }
    form.addEventListener('submit', send);
    if (btn) btn.addEventListener('click', send);
  });
})();

// أسهم للتنقل بين صور حفلات التوقيع على اللابتوب (الماوس لا يسحب)
// تُضاف من جديد كلما أعيد رسم قسم الكتب (مثلًا بعد فتح انطباعات القرّاء)
(function () {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  function addArrows() {
    document.querySelectorAll('[style*="scroll-snap-type"]').forEach(function (strip) {
      var hint = strip.nextElementSibling;
      if (!hint || hint.tagName !== 'P') return;
      if (hint.nextElementSibling && hint.nextElementSibling.hasAttribute('data-arrows')) return;
      var wrap = document.createElement('div');
      wrap.setAttribute('data-arrows', '');
      wrap.style.cssText = 'display:flex;gap:10px;margin-top:8px';
      [['→', 'الصور السابقة', 1], ['←', 'الصور التالية', -1]].forEach(function (b) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.textContent = b[0];
        btn.setAttribute('aria-label', b[1]);
        btn.style.cssText = 'width:48px;height:48px;border-radius:50%;border:2px solid #120F24;background:#FFF;color:#120F24;font:inherit;font-size:22px;font-weight:700;cursor:pointer';
        btn.addEventListener('click', function () {
          strip.scrollBy({ left: b[2] * strip.clientWidth * 0.8, behavior: 'smooth' });
        });
        wrap.appendChild(btn);
      });
      hint.textContent = 'تصفح المزيد من الصور';
      hint.parentNode.insertBefore(wrap, hint.nextSibling);
    });
  }
  addArrows();
  var books = document.querySelector('[data-island="books"]');
  if (books && window.MutationObserver) new MutationObserver(addArrows).observe(books, { childList: true });
})();
