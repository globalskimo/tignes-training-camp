// Vídeos de YouTube: se cargan solo al pulsar (youtube-nocookie)
document.querySelectorAll('button[data-id]').forEach(b => b.addEventListener('click', () => {
  const f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&rel=0';
  f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
  f.allowFullscreen = true; f.title = b.getAttribute('aria-label') || 'YouTube';
  f.className = b.className; b.replaceWith(f);
}));

// Pestañas de testimonios
const tabs = document.querySelectorAll('[data-tab]');
tabs.forEach(t => t.addEventListener('click', () => {
  tabs.forEach(x => x.setAttribute('aria-selected', x === t));
  document.querySelectorAll('[data-panel]').forEach(p => p.hidden = p.dataset.panel !== t.dataset.tab);
}));

// Botón de semana → marca la semana en el formulario
document.querySelectorAll('[data-week]').forEach(a => a.addEventListener('click', () => {
  const r = document.querySelectorAll('#pl input[type=radio]')[+a.dataset.week];
  if (r) r.checked = true;
}));

// Cabecera sólida al hacer scroll
const hd = document.getElementById('top');
const onScroll = () => hd.classList.toggle('solid', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

// Formulario → Google Forms
const form = document.getElementById('pl');
if (form) form.addEventListener('submit', async ev => {
  ev.preventDefault();
  const btn = form.querySelector('button[type=submit]'), label = btn.textContent;
  btn.disabled = true; btn.textContent = form.dataset.sending;
  form.querySelector('.fail').hidden = true;
  try {
    await fetch(form.action, { method: 'POST', mode: 'no-cors', body: new FormData(form) });
    [...form.children].forEach(c => { if (!c.classList.contains('done')) c.hidden = true; });
    form.querySelector('.done').hidden = false;
  } catch (e) {
    form.querySelector('.fail').hidden = false;
    btn.disabled = false; btn.textContent = label;
  }
});

if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelectorAll('video').forEach(v => v.pause());
