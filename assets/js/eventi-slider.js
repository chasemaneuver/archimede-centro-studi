const deck = document.getElementById('events-current');
const panel = document.querySelector('.event-controls');
const slides = [...deck.querySelectorAll('.event-card')];
const motion = matchMedia('(prefers-reduced-motion: reduce)');
const clock = document.createElement('span');
clock.className = 'event-clock';
clock.setAttribute('aria-hidden', 'true');
const fill = clock.appendChild(document.createElement('i'));
deck.append(clock);
let paused = motion.matches, animation, active, visible = false;

function syncClock() {
  if (!animation) return;
  if (paused || !visible || document.hidden || deck.contains(document.activeElement)) {
    animation.pause();
  } else {
    animation.play();
  }
}

function render(index) {
  animation?.cancel();
  animation = null;
  const items = slides.filter(card => !card.hidden);
  active = items.length ? items[(index + items.length) % items.length] : null;
  for (const card of slides) {
    card.classList.toggle('on-slide', card === active);
    card.inert = card !== active;
  }
  panel.hidden = items.length < 2;
  panel.querySelector('output').textContent = (items.indexOf(active)+1)+' / '+items.length;
  panel.querySelector('[data-pause]').textContent = paused ? 'Riprendi' : 'Pausa';
  clock.hidden = items.length < 2;
  if (!clock.hidden) {
    animation = fill.animate([{transform:'scaleX(0)'},{transform:'scaleX(1)'}],
      {duration:7000, fill:'both'});
    animation.onfinish = () => step(1);
    syncClock();
  }
}
function step(n) {
  render(slides.filter(c => !c.hidden).indexOf(active) + n);
}
deck.classList.add('event-slider');
const featured = slides.find(card => card.querySelector('a').getAttribute('href') === './io-tu-volontari.html');
panel.querySelector('[data-prev]').onclick = () => step(-1);
panel.querySelector('[data-next]').onclick = () => step(1);
panel.querySelector('[data-pause]').onclick = () => {paused = !paused; panel.querySelector('[data-pause]').textContent = paused ? 'Riprendi' : 'Pausa'; syncClock();};
document.querySelector('.archive-filters').addEventListener('click',()=>render(0));
document.addEventListener('visibilitychange',syncClock);
deck.addEventListener('focusin',syncClock);
deck.addEventListener('focusout',()=>setTimeout(syncClock,0));
motion.addEventListener('change',()=>{paused = motion.matches;panel.querySelector('[data-pause]').textContent = paused ? 'Riprendi' : 'Pausa';syncClock();});
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;syncClock();}).observe(deck);
render(Math.max(0, slides.filter(card => !card.hidden).indexOf(featured)));
