(() => {
  // Mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      nav.classList.toggle('open', open);
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && nav.classList.contains('open')) { btn.click(); btn.focus(); }
    });
  }

  // Header border on scroll
  const header = document.querySelector('.site-header');
  const onScroll = () => header && header.classList.toggle('scrolled', window.scrollY > 8);
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  // Reveal on scroll
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { threshold: 0.12 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('in'));

  // Intro video chapters
  const iv = document.getElementById('intro-video');
  const chaps = [...document.querySelectorAll('.chap')];
  if (iv && chaps.length) {
    chaps.forEach(b => b.addEventListener('click', () => { iv.currentTime = +b.dataset.t + 0.01; iv.play().catch(() => {}); }));
    const mark = () => { let cur = chaps[0]; chaps.forEach(b => { if (iv.currentTime >= +b.dataset.t) cur = b; }); chaps.forEach(b => { b.classList.toggle('active', b === cur); b.setAttribute('aria-pressed', b === cur); }); };
    iv.addEventListener('timeupdate', mark); mark();
  }
  // Looping demo clips: respect reduced motion, pause when off-screen
  const loops = document.querySelectorAll('video.loop');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) loops.forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  else if ('IntersectionObserver' in window) {
    const vo = new IntersectionObserver(es => es.forEach(e => e.isIntersecting ? e.target.play().catch(() => {}) : e.target.pause()), { threshold: 0.2 });
    loops.forEach(v => vo.observe(v));
  }

  // Contact form: sends straight to hello@noorsync.com via FormSubmit (free, no server).
  const ENDPOINT = 'https://formsubmit.co/ajax/hello@noorsync.com';
  const form = document.getElementById('inquiry');
  if (!form) return;
  const status = form.querySelector('.form-status');
  const sendBtn = form.querySelector('button[type=submit]');
  const type = new URLSearchParams(location.search).get('type');
  if (type && form.type.querySelector(`option[value="${CSS.escape(type)}"]`)) form.type.value = type;
  const PKG = { 'ai-readiness': 'AI Readiness Assessment', 'ai-pilot': 'AI Assistant Pilot', 'software-launch': 'Software Launch', 'qa-audit': 'Quality & Security Audit', 'dedicated-team': 'Dedicated Team', 'care-maintenance': 'Care & Maintenance' };
  const pkg = new URLSearchParams(location.search).get('pkg');
  if (pkg && PKG[pkg]) form.project.value = PKG[pkg] + ' (package)';
  const say = (msg, err) => { status.textContent = msg; status.className = 'form-status' + (err ? ' err' : ''); };

  form.addEventListener('submit', async ev => {
    ev.preventDefault();
    let first = null;
    form.querySelectorAll('[required]').forEach(f => {
      const bad = f.type === 'checkbox' ? !f.checked : !f.value.trim() || (f.type === 'email' && !f.checkValidity());
      f.setAttribute('aria-invalid', bad);
      if (bad && !first) first = f;
    });
    if (first) { say('Please complete the required fields.', true); first.focus(); return; }
    const d = new FormData(form);
    if (d.get('_honey')) return; // bot
    const typeLabel = form.type.options[form.type.selectedIndex].text;
    const services = d.getAll('services').join(', ') || '—';
    const subject = `Website inquiry: ${typeLabel} — ${d.get('org')}`;
    const fields = {
      'Name': d.get('name'), 'Organization': d.get('org'), 'Email': d.get('email'),
      'Phone': d.get('phone') || '—', 'Opportunity type': typeLabel,
      'Project / solicitation': d.get('project') || '—', 'Response due': d.get('due') || '—',
      'Services': services, 'Message': d.get('message')
    };
    const body = Object.entries(fields).map(([k, v]) => k === 'Message' ? `\n${v}` : `${k}: ${v}`).join('\n');
    sendBtn.disabled = true; sendBtn.textContent = 'Sending…'; say('');
    const payload = new FormData();
    Object.entries({ ...fields, _subject: subject, _replyto: d.get('email'), _template: 'table', _captcha: 'false' })
      .forEach(([k, v]) => payload.append(k, v));
    const done = () => {
      form.reset();
      form.querySelectorAll('[aria-invalid]').forEach(f => f.removeAttribute('aria-invalid'));
      say('Thank you. Your inquiry was sent, and we will reply within one business day.');
      form.dataset.sent = 'true';
    };
    try {
      // The form service can take up to a minute to reply even though delivery succeeds.
      // sendBeacon hands the message to the browser, which finishes delivering it in the background.
      if (navigator.sendBeacon && navigator.sendBeacon(ENDPOINT, payload)) { done(); return; }
      const ac = new AbortController(); const timer = setTimeout(() => ac.abort(), 90000);
      const res = await fetch(ENDPOINT, { method: 'POST', body: payload, headers: { 'Accept': 'application/json' }, signal: ac.signal });
      clearTimeout(timer);
      const data = await res.json().catch(() => ({}));
      if (!res.ok || String(data.success) === 'false') throw new Error(data.message || res.status);
      done();
    } catch (e) {
      say('Sorry, your inquiry could not be sent right now. Please try again in a moment, or email hello@noorsync.com.', true);
      form.dataset.sent = 'false';
    } finally {
      sendBtn.disabled = false; sendBtn.textContent = 'Send Inquiry';
    }
  });
})();
