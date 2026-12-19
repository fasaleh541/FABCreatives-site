// Forms: send the filled form to WhatsApp (booking and contact) or by email (newsletter).
// The WhatsApp number and email are read from the contact links on the page,
// so changing them in the contact section changes them here too.
// مفتاح Web3Forms: يرسل نسخة من نموذج التواصل إلى بريد فاطمة تلقائيًا (خدمة مجانية).
// المفتاح ليس سرًا، صُمم ليوضع في صفحات الموقع. إذا تُرك فارغًا يعمل واتساب وحده.
var WEB3FORMS_KEY = '588392b0-42e2-4aae-a02a-26ee1e7d13b8';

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

  // نموذج التواصل: تحقق من الحقول، ثم واتساب + نسخة إلى البريد بضغطة واحدة
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function fieldOf(form, sel) { return form.querySelector(sel); }
  function setErr(f, msg) {
    var lab = f.closest('label');
    var e = lab.querySelector('.ferr');
    if (!msg) { if (e) e.remove(); f.removeAttribute('aria-invalid'); return; }
    if (!e) { e = document.createElement('span'); e.className = 'ferr'; e.setAttribute('role', 'alert');
      e.style.cssText = 'font-size:14px;font-weight:700;color:#120F24'; lab.appendChild(e); }
    e.textContent = '⚠ ' + msg; f.setAttribute('aria-invalid', 'true');
  }
  function validate(form) {
    var name = form.querySelector('input[type="text"]');
    var email = fieldOf(form, 'input[type="email"]');
    var idea = fieldOf(form, 'textarea');
    var bad = [];
    var checks = [
      [name, name.value.trim() ? '' : 'اكتبوا الاسم'],
      [email, !email.value.trim() ? 'اكتبوا البريد الإلكتروني' : (EMAIL_RE.test(email.value.trim()) ? '' : 'البريد الإلكتروني غير صحيح')],
      [idea, idea.value.trim() ? '' : 'اكتبوا فكرتكم باختصار']
    ];
    checks.forEach(function (c) { setErr(c[0], c[1]); if (c[1]) bad.push(c[0]); });
    if (bad.length) bad[0].focus();
    return !bad.length;
  }
  function status(form, msg) {
    var s = form.querySelector('.fstatus');
    if (!s) { s = document.createElement('p'); s.className = 'fstatus'; s.setAttribute('role', 'status');
      s.style.cssText = 'grid-column:1/-1;margin:0;font-weight:700;color:#120F24'; form.appendChild(s); }
    s.textContent = msg;
  }
  document.querySelectorAll('form[data-contact]').forEach(function (form) {
    var btn = form.querySelector('button');
    form.querySelectorAll('input,textarea').forEach(function (f) {
      f.addEventListener('input', function () { if (f.getAttribute('aria-invalid')) setErr(f, ''); });
    });
    function send(e) {
      e.preventDefault();
      if (!validate(form)) return;
      var l = lines(form);
      var title = form.getAttribute('data-wa-form');
      // واتساب أولًا وبشكل مباشر، حتى لا يمنعه المتصفح
      window.open('https://wa.me/' + wa + '?text=' + encodeURIComponent(title + '\n\n' + l.join('\n')), '_blank', 'noopener');
      if (!WEB3FORMS_KEY) { status(form, 'فُتح واتساب لإرسال رسالتكم.'); return; }
      var email = form.querySelector('input[type="email"]').value.trim();
      var name = form.querySelector('input[type="text"]').value.trim();
      status(form, 'فُتح واتساب، وجارٍ إرسال نسخة إلى البريد…');
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', keepalive: true,
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ access_key: WEB3FORMS_KEY, subject: title + ' — ' + name, from_name: name,
          replyto: email, message: l.join('\n') })
      }).then(function (r) { return r.json(); }).then(function (d) {
        status(form, d && d.success ? 'وصلت رسالتكم بالبريد أيضًا. شكرًا لكم.' : 'فُتح واتساب، لكن تعذر إرسال نسخة البريد.');
      }).catch(function () { status(form, 'فُتح واتساب، لكن تعذر إرسال نسخة البريد.'); });
    }
    form.addEventListener('submit', send);
    if (btn) btn.addEventListener('click', send);
  });

  document.querySelectorAll('form[data-wa-form]:not([data-contact])').forEach(function (form) {
    var btn = form.querySelector('button');
    // الحقول الإلزامية في نموذج الحجز: الاسم ووسيلة التواصل
    var required = [];
    form.querySelectorAll('label').forEach(function (lab) {
      var f = lab.querySelector('input[type="text"],input[type="email"],input[type="tel"]');
      var t = lab.childNodes[0] && lab.childNodes[0].textContent.trim();
      if (!f) return;
      if (t === 'الاسم') required.push([f, 'اكتبوا الاسم']);
      else if (t === 'البريد أو الهاتف') required.push([f, 'اكتبوا البريد أو رقم الهاتف']);
    });
    required.forEach(function (r) {
      r[0].addEventListener('input', function () { if (r[0].getAttribute('aria-invalid')) setErr(r[0], ''); });
    });
    function send(e) {
      e.preventDefault();
      var bad = [];
      required.forEach(function (r) { var m = r[0].value.trim() ? '' : r[1]; setErr(r[0], m); if (m) bad.push(r[0]); });
      if (bad.length) { bad[0].focus(); return; }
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

// أسهم للتنقل بين صور الشرائط (حفلات التوقيع، اللقاءات) على اللابتوب (الماوس لا يسحب)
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
  if (window.MutationObserver) document.querySelectorAll('[data-island]').forEach(function (isl) {
    new MutationObserver(addArrows).observe(isl, { childList: true, subtree: true });
  });
})();

// Date fields: choose from the calendar only (no typing).
(function () {
  function openPicker(el) { try { if (el.showPicker) el.showPicker(); } catch (e) {} }
  var now = new Date();
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  var today = now.getFullYear() + '-' + pad(now.getMonth() + 1) + '-' + pad(now.getDate());
  document.querySelectorAll('input[type="date"]').forEach(function (el) {
    el.min = today; // no past dates (computed from the visitor's device clock)
    el.addEventListener('change', function () { if (el.value && el.value < el.min) el.value = ''; });
    el.addEventListener('click', function () { openPicker(el); });
    el.addEventListener('keydown', function (e) {
      if (e.key === 'Tab') return;
      e.preventDefault();
      if (e.key === 'Enter' || e.key === ' ') openPicker(el);
    });
    el.addEventListener('paste', function (e) { e.preventDefault(); });
  });
})();
