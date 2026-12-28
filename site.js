{
  const g = document.querySelector('.gallery');
  const go = d => g.scrollBy({left: d * g.clientWidth * 0.8, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'});
  document.querySelectorAll('.arrows button').forEach(b => b.addEventListener('click', () => go(+b.dataset.d)));
  g.addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
  document.querySelectorAll('.yt').forEach(b => b.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&rel=0';
    f.title = 'YouTube'; f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
    f.className = 'ytf'; b.replaceWith(f);
  }));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) document.querySelector('.hero video')?.pause();
}
