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

  document.querySelectorAll('.habit-demo').forEach(demo => {
    demo.addEventListener('change', () => {
      const count = demo.querySelectorAll('input:checked').length;
      const progress = demo.querySelector('progress');
      progress.value = count;
      demo.querySelector('output').value = count + ' of ' + progress.max + ' complete';
    });
  });

  // Contact form: sends straight to hello@noorsync.com through NoorSync's own Google Apps Script (no ads, no third-party service).
  const ENDPOINT = 'https://script.google.com/macros/s/AKfycbyfqNgYWNWmLUhMZDw_XhsDzuF_rDDD2MGNhrFRwXrfincQRec3GlVxgUuTNCB26m6gPA/exec';
  const form = document.getElementById('inquiry');
  if (!form) return;
  const status = form.querySelector('.form-status');
  const sendBtn = form.querySelector('button[type=submit]');
  const type = new URLSearchParams(location.search).get('type');
  if (type && form.type.querySelector(`option[value="${CSS.escape(type)}"]`)) form.type.value = type;
  const syncMeeting = () => {
    const meeting = form.type.value === 'consultation';
    form.querySelector('#meeting').hidden = !meeting;
    form.availability.disabled = !meeting;
    form.availability.required = meeting;
  };
  form.type.addEventListener('change', syncMeeting);
  syncMeeting();
  const PKG = { 'mobile': 'Mobile App Launch', 'ai-assurance': 'AI Assurance Review', 'ai-readiness': 'AI Readiness Assessment', 'ai-pilot': 'AI Assistant Pilot', 'software-launch': 'Software Launch', 'qa-audit': 'Quality & Security Audit', 'dedicated-team': 'Dedicated Team', 'care-maintenance': 'Care & Maintenance' };
  const pkg = new URLSearchParams(location.search).get('pkg');
  if (pkg && Object.hasOwn(PKG, pkg)) {
    form.project.value = PKG[pkg] + ' (package)';
    const service = { mobile: 'iOS and Android development', 'ai-assurance': 'AI evaluation and governance' }[pkg];
    for (const box of form.querySelectorAll('[name="services"]')) {
      if (box.value === service) box.checked = true;
    }
  }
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
      'Services': services, 'Message': d.has('availability')
        ? 'Preferred meeting times: ' + d.get('availability') + '\n' + d.get('message')
        : d.get('message')
    };
    const body = Object.entries(fields).map(([k, v]) => k === 'Message' ? `\n${v}` : `${k}: ${v}`).join('\n');
    sendBtn.disabled = true; sendBtn.textContent = 'Sending…'; say('');
    const payload = new URLSearchParams({ ...fields, _subject: subject, _honey: d.get('_honey') || '' });
    const done = () => {
      form.reset();
      syncMeeting();
      form.querySelectorAll('[aria-invalid]').forEach(f => f.removeAttribute('aria-invalid'));
      say('Thank you. Your inquiry was sent, and we will reply within one business day.');
      form.dataset.sent = 'true';
    };
    const ac = new AbortController(); const timer = setTimeout(() => ac.abort(), 30000);
    try {
      // form-encoded "simple" request: no CORS preflight, fast, and the reply is readable
      const res = await fetch(ENDPOINT, { method: 'POST', body: payload, signal: ac.signal });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || data.success !== true) throw new Error(data.message || res.status);
      done();
    } catch (e) {
      say('Sorry, your inquiry could not be sent right now. Please try again in a moment, or email hello@noorsync.com.', true);
      form.dataset.sent = 'false';
    } finally {
      clearTimeout(timer);
      sendBtn.disabled = false; sendBtn.textContent = 'Send Inquiry';
    }
  });
})();
