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
