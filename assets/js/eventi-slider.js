const deck = document.getElementById('events-current');
const panel = document.querySelector('.event-controls');
const slides = [...deck.querySelectorAll('.event-card')];
const motion = matchMedia('(prefers-reduced-motion: reduce)');
let paused = motion.matches, timer, active, visible = false;

function render(index) {
  clearTimeout(timer);
  const items = slides.filter(card => !card.hidden);
  active = items.length ? items[(index + items.length) % items.length] : null;
  for (const card of slides) {
    card.classList.toggle('on-slide', card === active);
    card.inert = card !== active;
  }
  panel.hidden = items.length < 2;
  panel.querySelector('output').textContent = (items.indexOf(active)+1)+' / '+items.length;
  panel.querySelector('[data-pause]').textContent = paused ? 'Riprendi' : 'Pausa';
  if (!paused && visible && !document.hidden && items.length > 1 && !deck.contains(document.activeElement)) {
    timer = setTimeout(() => step(1), 7000);
  }
}
function step(n) {
  render(slides.filter(c => !c.hidden).indexOf(active) + n);
}
deck.classList.add('event-slider');
const featured = slides.find(card => card.querySelector('a').getAttribute('href') === './io-tu-volontari.html');
panel.querySelector('[data-prev]').onclick = () => step(-1);
panel.querySelector('[data-next]').onclick = () => step(1);
panel.querySelector('[data-pause]').onclick = () => {paused = !paused; step(0);};
document.querySelector('.archive-filters').addEventListener('click',()=>render(0));
document.addEventListener('visibilitychange',()=>step(0));
deck.addEventListener('focusin',()=>clearTimeout(timer));
deck.addEventListener('focusout',()=>setTimeout(()=>step(0),0));
motion.addEventListener('change',()=>{paused = motion.matches;step(0);});
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;step(0);}).observe(deck);
render(Math.max(0, slides.filter(card => !card.hidden).indexOf(featured)));
