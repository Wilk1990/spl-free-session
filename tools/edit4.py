"""Dec 7: inquiry forms hand the request to a hidden Onepage form on the same page (Onepage Leads + email forwarding) instead of opening the visitor's mail app."""
import io
def load(p): return io.open(p,encoding='utf-8').read()
def save(p,s): io.open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,'expected %d found %d: %r'%(n,c,a[:60]); return s.replace(a,b)

NOTE_OLD='<p class="spl-rform-note full" id="splRentalOk" hidden>Your email app should open with the inquiry filled in. If it does not, write to info@soccerperformancelabinc.com.</p>'
NOTE_NEW='<div class="spl-rform-msg full" id="splRentalOk" role="status" aria-live="polite" hidden></div>'

r=load('c/rental.html')
r=rep(r,'<form class="spl-rform spl-reveal-r" id="splRentalForm" novalidate>','<form class="spl-rform spl-reveal-r" id="splRentalForm" data-kind="Facility Rental Inquiry (page /facility-rental)" novalidate>')
r=rep(r,NOTE_OLD,NOTE_NEW)
save('c/rental.html',r)

k=load('mk_club.py')
k=rep(k,'<form class="spl-rform spl-reveal-r" id="splRentalForm" novalidate>','<form class="spl-rform spl-reveal-r" id="splRentalForm" data-kind="Club Rental Inquiry (page /clubrental)" novalidate>')
k=rep(k,NOTE_OLD,NOTE_NEW)
save('mk_club.py',k)

j=load('c/script.js')
i=j.index('  /* ---------- v3: club rental inquiry opens a ready to send email ---------- */')
e=j.rindex('})();')
NEW=r'''  /* ---------- v9: inquiry forms hand the request to the hidden Onepage form on the same page.
     That form is a normal Onepage form element placed below the footer, so every request lands in
     Onepage Leads and is forwarded by the email integration set up there. ---------- */
  (function () {
    var form = document.getElementById('splRentalForm');
    if (!form) return;
    var MAIL = 'info@soccerperformancelabinc.com';
    var msg = document.getElementById('splRentalOk');
    var btn = form.querySelector('button[type="submit"]');
    var btnHtml = btn ? btn.innerHTML : '';

    /* option buttons on the club page preselect the option in the form */
    var picks = root.querySelectorAll('[data-pick]');
    for (var p = 0; p < picks.length; p++) {
      picks[p].addEventListener('click', function () {
        var sel = form.querySelector('select[name="option"]'), n = parseInt(this.getAttribute('data-pick'), 10);
        if (sel && n && sel.options[n - 1]) sel.selectedIndex = n - 1;
      });
    }

    function nativeRow() {
      var el = document.querySelector('.one-kit-form-element');
      while (el && !(el.classList && el.classList.contains('con-kit-row'))) el = el.parentElement;
      return el;
    }
    function hideNative() { var row = nativeRow(); if (row) row.style.setProperty('display', 'none', 'important'); }
    hideNative();
    document.addEventListener('DOMContentLoaded', hideNative);
    window.addEventListener('load', hideNative);

    /* Onepage inputs are React controlled, so the value has to go in through the native setter */
    function setVal(el, v) {
      var proto = el.tagName === 'TEXTAREA' ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
      Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, v);
      el.dispatchEvent(new Event('input', { bubbles: true }));
      el.dispatchEvent(new Event('change', { bubbles: true }));
      el.dispatchEvent(new Event('blur', { bubbles: true }));
    }

    function sendNative(name, email, details, cb) {
      var row = nativeRow(), finished = false, original = window.fetch, wrapped = null, timer = null, poll = null;
      function end(ok) {
        if (finished) return;
        finished = true;
        if (timer) clearTimeout(timer);
        if (poll) clearInterval(poll);
        if (wrapped && window.fetch === wrapped) window.fetch = original;
        cb(ok);
      }
      if (!row) return end(false);
      var n = row.querySelector('input[type="text"]'), m = row.querySelector('input[type="email"]'), t = row.querySelector('textarea');
      var all = row.querySelectorAll('button'), send = null;
      for (var b = 0; b < all.length; b++) if (!/verification/.test(all[b].className)) send = all[b];
      if (!n || !m || !t || !send) return end(false);
      try {
        /* watch the one request Onepage sends for this lead, so the visitor only sees "sent" when it really was */
        wrapped = function (u, o) {
          var pr = original.apply(this, arguments);
          try {
            var url = String((u && u.url) || u);
            if (/crm-service/.test(url) && o && typeof o.body === 'string' && o.body.indexOf('leadV2.create') > -1) {
              pr.then(function (res) {
                res.clone().json().then(function (data) { end(res.ok && !(data && data.error)); }, function () { end(res.ok); });
              }, function () { end(false); });
            }
          } catch (err) {}
          return pr;
        };
        window.fetch = wrapped;
        setVal(n, name); setVal(m, email); setVal(t, details);
        setTimeout(function () { try { send.click(); } catch (err) { end(false); } }, 80);
        /* second signal: after a successful send Onepage swaps its form for a thank you block */
        poll = setInterval(function () { if (!row.querySelector('textarea')) end(true); }, 300);
        timer = setTimeout(function () { end(false); }, 12000);
      } catch (err) { end(false); }
    }

    function show(ok, mailto) {
      if (!msg) return;
      msg.className = 'spl-rform-msg full' + (ok ? '' : ' is-err');
      msg.innerHTML = ok
        ? '<b>Thank you. Your inquiry has been sent.</b><span>It went straight to the Soccer Performance Lab team.</span>'
        : '<b>That did not go through.</b><span>Please send your inquiry by email to <a href="' + mailto + '">' + MAIL + '</a>. Your details are already filled in.</span>';
      msg.hidden = false;
    }

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.getAttribute('data-busy') || form.classList.contains('is-sent')) return;
      var req = form.querySelectorAll('[required]'), bad = null;
      for (var q = 0; q < req.length; q++) {
        var miss = !req[q].value || (req[q].type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(req[q].value));
        req[q].classList.toggle('is-bad', miss);
        if (miss && !bad) bad = req[q];
      }
      if (bad) { bad.focus(); return; }
      var val = function (nm) { var el = form.querySelector('[name="' + nm + '"]'); return el ? el.value.replace(/^\s+|\s+$/g, '') : ''; };
      var lines = [], mailLines = [], els = form.querySelectorAll('[name]');
      for (var i = 0; i < els.length; i++) {
        var el = els[i]; if (!el.value) continue;
        var line = (el.getAttribute('data-label') || el.name) + ': ' + el.value;
        mailLines.push(line);
        if (el.name !== 'name' && el.name !== 'email') lines.push(line);
      }
      var kind = form.getAttribute('data-kind') || 'Rental Inquiry';
      var club = val('club');
      var mailto = 'mailto:' + MAIL + '?subject=' + encodeURIComponent(kind.replace(/\s*\(.*\)$/, '') + (club ? ' / ' + club : '')) + '&body=' + encodeURIComponent(mailLines.join('\n'));
      form.setAttribute('data-busy', '1');
      if (msg) msg.hidden = true;
      if (btn) { btn.disabled = true; btn.innerHTML = '<span class="spl-btn-in">Sending ...</span>'; }
      sendNative(val('name'), val('email'), kind + '\n' + lines.join('\n'), function (ok) {
        form.removeAttribute('data-busy');
        if (btn) { btn.disabled = false; btn.innerHTML = btnHtml; }
        if (ok) { form.classList.add('is-sent'); track('spl_rental_inquiry', club); }
        show(ok, mailto);
      });
    });
  })();

'''
j=j[:i]+NEW+j[e:]
save('c/script.js',j)

c=load('c/styles.css')
c+='''
/* v9 (Dec 7): the Onepage form that feeds Leads sits below the footer and stays hidden, our own form hands the data to it */
.con-kit-row:has(.one-kit-form-element){display:none!important}
.spl .spl-rform-msg{padding:16px 18px;border:1px solid rgba(158,233,229,.45);background:rgba(158,233,229,.07)}
.spl .spl-rform-msg b{display:block;font-family:var(--font-head);font-weight:900;font-size:15px;line-height:1.3;letter-spacing:.04em;text-transform:uppercase;color:#fff}
.spl .spl-rform-msg span{display:block;margin-top:6px;font-family:var(--font-body);font-size:14.5px;line-height:1.5;color:var(--text)}
.spl .spl-rform-msg.is-err{border-color:rgba(255,77,77,.6);background:rgba(255,77,77,.08)}
.spl .spl-rform-msg a{color:var(--orange-3);border-bottom:1px solid rgba(255,140,56,.5)}
.spl .spl-rform.is-sent button{display:none}
.spl .spl-rform button[disabled]{opacity:.6;cursor:default}
'''
save('c/styles.css',c)
