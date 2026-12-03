const filterButtons = document.querySelectorAll('.track-filter');
const trackItems = document.querySelectorAll('.track-item');
const themeToggle = document.getElementById('theme-toggle');
const regForm = document.getElementById('mini-reg-form');
const regStatus = document.getElementById('mini-reg-status');

filterButtons.forEach((btn) => {
  btn.addEventListener('click', () => {
    filterButtons.forEach((b) => b.classList.remove('active'));
    btn.classList.add('active');
    const target = btn.dataset.filter;
    trackItems.forEach((item) => {
      item.hidden = target !== 'all' && item.dataset.track !== target;
    });
  });
});

themeToggle.addEventListener('click', () => {
  const active = document.body.classList.toggle('high-contrast');
  themeToggle.setAttribute('aria-pressed', String(active));
  themeToggle.textContent = active ? 'Standard Mode' : 'High Contrast Mode';
});

const syncFieldAria = (el) => {
  if (!el.matches?.('input, select')) return;
  const invalid = el.matches(':user-invalid');
  el.setAttribute('aria-invalid', String(invalid));
  const errId = el.dataset.error;
  if (!errId) return;
  const ids = (el.getAttribute('aria-describedby') || '')
    .split(/\s+/)
    .filter((id) => id && id !== errId);
  if (invalid) ids.push(errId);
  if (ids.length) el.setAttribute('aria-describedby', ids.join(' '));
  else el.removeAttribute('aria-describedby');
};

regForm.querySelectorAll('input, select').forEach((el) => {
  el.setAttribute('aria-invalid', 'false');
  el.addEventListener('blur', () => syncFieldAria(el));
  el.addEventListener('input', () => syncFieldAria(el));
  el.addEventListener('change', () => syncFieldAria(el));
  el.addEventListener('invalid', () => syncFieldAria(el));
});

regForm.addEventListener('submit', (e) => {
  if (!regForm.checkValidity()) {
    e.preventDefault();
    const firstInvalid = regForm.querySelector(':invalid');
    firstInvalid?.focus();
    return;
  }
  e.preventDefault();
  const data = new FormData(regForm);
  regStatus.textContent = `Seat confirmed for ${data.get('name')} in "${data.get('track')}".`;
  regStatus.classList.remove('d-none');
  regForm.reset();
  regForm.querySelectorAll('input, select').forEach((el) => {
    el.setAttribute('aria-invalid', 'false');
  });
});
