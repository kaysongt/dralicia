// Live countdown to the first retreat day (Arizona stays on UTC-7 all year).
const countdown = document.getElementById('az-countdown');
if (countdown) {
  const start = Date.parse('2027-05-13T00:00:00-07:00');
  const units = ['days', 'hours', 'mins', 'secs'].map(unit => countdown.querySelector(`[data-unit="${unit}"]`));
  const tick = () => {
    const left = Math.floor((start - Date.now()) / 1000);
    if (left <= 0) return false;
    [Math.floor(left / 86400), Math.floor(left % 86400 / 3600), Math.floor(left % 3600 / 60), left % 60]
      .forEach((value, i) => { units[i].textContent = i ? String(value).padStart(2, '0') : String(value); });
    return true;
  };
  if (tick()) {
    document.getElementById('az-countdown-fallback').classList.add('sr-only');
    countdown.hidden = false;
    setInterval(tick, 1000);
  }
}

// Phone booking bar: shown only between the hero and the booking sections.
const stickyBar = document.getElementById('az-sticky');
if (stickyBar && 'IntersectionObserver' in window) {
  const inView = new Set();
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => { if (entry.isIntersecting) inView.add(entry.target); else inView.delete(entry.target); });
    stickyBar.classList.toggle('is-visible', inView.size === 0);
  });
  ['az-hero', 'reserve', 'az-closing', 'contact']
    .map(id => document.getElementById(id)).filter(Boolean).forEach(el => observer.observe(el));
}

// Record checkout clicks in Google Analytics (no personal data).
document.querySelectorAll('a[data-room]').forEach(link => link.addEventListener('click', () => {
  if (typeof window.gtag !== 'function') return;
  const price = Number(link.dataset.price);
  window.gtag('event', 'begin_checkout', { currency: 'USD', value: price, items: [{ item_name: `Desert BLOOM ${link.dataset.room}`, price }] });
}));
