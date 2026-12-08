const filters = [...document.querySelectorAll('.review-filter')];
const cards = [...document.querySelectorAll('.review-card')];
const count = document.querySelector('.review-count');
const reviewMore = document.querySelector('.review-more');
const reviewMoreButton = document.getElementById('review-more');
const grid = document.getElementById('review-grid');
const pager = document.querySelector('.review-pager');
const [previous, nextPage] = pager.querySelectorAll('button');
const pageSize = 3;
let page = 0;
let category = 'tutte';
let visibleReviews = 3;
document.querySelector('.review-tools').hidden = false;
reviewMore.hidden = false;
function matchingReviews() {
  return cards.filter(card => category === 'tutte' || card.dataset.category === category);
}
function renderReviews() {
  const matching = matchingReviews();
  const paged = category === 'tutte';
  const start = paged ? page * pageSize : 0;
  const shown = new Set(matching.slice(start, paged ? start + pageSize : visibleReviews));
  grid.classList.toggle('is-paged', paged);
  pager.hidden = !paged || matching.length <= pageSize;
  reviewMore.hidden = paged || visibleReviews >= matching.length;
  previous.disabled = page === 0;
  nextPage.disabled = start + pageSize >= matching.length;
  cards.forEach(card => {card.hidden = !shown.has(card);});
  filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
  count.textContent = (paged && shown.size ? (start + 1) + '–' + (start + shown.size) : shown.size) + ' di ' + matching.length + ' recensioni';
  reviewMoreButton.hidden = visibleReviews >= matching.length;
}
filters.forEach(button => button.addEventListener('click', () => {
  category = button.dataset.filter;
  page = 0;
  visibleReviews = 3;
  renderReviews();
}));
reviewMoreButton.addEventListener('click', () => {
  const next = matchingReviews()[visibleReviews];
  visibleReviews += 3;
  renderReviews();
  if (next) {
    next.tabIndex = -1;
    next.focus({preventScroll: true});
  }
});
// Reveal a review reached by a direct link outside the first three.
function revealLinkedReview() {
  const index = cards.findIndex(card => '#' + card.id === location.hash);
  if (index < 0) return;
  category = 'tutte';
  page = Math.floor(index / pageSize);
  renderReviews();
  cards[index].scrollIntoView({block: 'start'});
}
renderReviews();
revealLinkedReview();
window.addEventListener('hashchange', revealLinkedReview);

function turnPage(direction) {
  const target = page + direction;
  if (category !== 'tutte' || target < 0 || target * pageSize >= cards.length) return;
  page = target;
  renderReviews();
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    grid.animate([{transform:'translateX(' + direction * 24 + 'px)', opacity:.6},
                  {transform:'translateX(0)', opacity:1}], {duration:220, easing:'ease-out'});
  }
}
previous.addEventListener('click', () => turnPage(-1));
nextPage.addEventListener('click', () => turnPage(1));
let gesture;
grid.addEventListener('touchstart', event => {
  gesture = category === 'tutte' && event.touches.length === 1 ? event.touches[0] : null;
}, {passive:true});
grid.addEventListener('touchcancel', () => { gesture = null; });
grid.addEventListener('touchend', event => {
  if (!gesture) return;
  const touch = event.changedTouches[0];
  const dx = touch.clientX - gesture.clientX;
  const dy = touch.clientY - gesture.clientY;
  gesture = null;
  if (Math.abs(dx) > 55 && Math.abs(dx) > 1.5 * Math.abs(dy)) turnPage(dx < 0 ? 1 : -1);
}, {passive:true});
