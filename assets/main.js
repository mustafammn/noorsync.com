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

  // Contact form: no server needed. Builds an email to hello@noorsync.com.
  const form = document.getElementById('inquiry');
  if (!form) return;
  const status = form.querySelector('.form-status');
  const type = new URLSearchParams(location.search).get('type');
  if (type && form.type.querySelector(`option[value="${CSS.escape(type)}"]`)) form.type.value = type;

  form.addEventListener('submit', ev => {
    ev.preventDefault();
    let first = null;
    form.querySelectorAll('[required]').forEach(f => {
      const bad = f.type === 'checkbox' ? !f.checked : !f.value.trim() || (f.type === 'email' && !f.checkValidity());
      f.setAttribute('aria-invalid', bad);
      if (bad && !first) first = f;
    });
    if (first) {
      status.textContent = 'Please complete the required fields.';
      status.className = 'form-status err';
      first.focus();
      return;
    }
    const d = new FormData(form);
    const typeLabel = form.type.options[form.type.selectedIndex].text;
    const services = d.getAll('services').join(', ') || '—';
    const subject = `Inquiry: ${typeLabel} — ${d.get('org')}`;
    const body = [
      `Name: ${d.get('name')}`, `Organization: ${d.get('org')}`, `Email: ${d.get('email')}`,
      `Phone: ${d.get('phone') || '—'}`, `Opportunity type: ${typeLabel}`,
      `Project / solicitation: ${d.get('project') || '—'}`, `Response due: ${d.get('due') || '—'}`,
      `Services: ${services}`, '', d.get('message')
    ].join('\n');
    const mailto = `mailto:hello@noorsync.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    form.dataset.mailto = mailto;
    location.href = mailto;
    status.textContent = 'Your email app should open with the inquiry ready to send. If it doesn’t, email hello@noorsync.com directly.';
    status.className = 'form-status';
  });
})();
