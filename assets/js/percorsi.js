const canHover=window.matchMedia('(hover: hover) and (pointer: fine)');
document.querySelectorAll('.flip-card').forEach(card=>{
  const front=card.querySelector('.flip-front');
  const back=card.querySelector('.flip-back');
  const button=card.querySelector('.flip-toggle');
  const label=button.querySelector('.flip-toggle-label');
  const title=front.querySelector('h3').textContent;
  let expanded=false;
  let pinned=false;
  let suppressHover=false;
  function showDetails(open){
    expanded=open;
    card.classList.toggle('is-flipped',open);
    front.setAttribute('aria-hidden',String(open));
    front.inert=open;
    back.setAttribute('aria-hidden',String(!open));
    back.inert=!open;
    button.setAttribute('aria-expanded',String(open));
    const action=open?(pinned?'Torna alla descrizione':'Mantieni aperti i dettagli'):'Scopri i dettagli';
    button.setAttribute('aria-label',`${action}: ${title}`);
    label.textContent=action;
  }
  card.classList.add('is-enhanced');
  button.hidden=false;
  showDetails(false);
  card.addEventListener('pointerenter',event=>{if(canHover.matches&&event.pointerType==='mouse'&&!pinned&&!suppressHover)showDetails(true);});
  card.addEventListener('pointerleave',()=>{suppressHover=false;if(!pinned&&!card.contains(document.activeElement))showDetails(false);});
  button.addEventListener('click',()=>{if(pinned){pinned=false;suppressHover=true;showDetails(false);}else{pinned=true;showDetails(true);}});
  card.addEventListener('focusout',event=>{if(event.relatedTarget&&!card.contains(event.relatedTarget)&&!pinned)showDetails(false);});
  card.addEventListener('keydown',event=>{if(event.key==='Escape'&&expanded){event.preventDefault();pinned=false;showDetails(false);button.focus();}});
});


const filters = document.querySelector('.service-filters');
if (filters) {
  const buttons = filters.querySelectorAll('button');
  const services = document.querySelectorAll('#service-grid [data-ambiti]');
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const section = filters.closest('.services');
  function selectGroup(group) {
    section.classList.remove('awaiting-choice');
    let index = 0;
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(button.dataset.serviceFilter === group));
    }
    for (const service of services) {
      service.hidden = group !== 'tutti' && !service.dataset.ambiti.split(' ').includes(group);
      if (!service.hidden && !reducedMotion.matches) {
        const x = index % 2 ? 10 : -10;
        service.animate([
          {opacity: 0, transform: `translate(${x}px, 12px)`},
          {opacity: 1, transform: 'none'}
        ], {duration: 280, delay: (index++ % 3) * 55, fill: 'backwards'});
      }
    }
  }
  for (const button of buttons) {
    button.addEventListener('click', () => selectGroup(button.dataset.serviceFilter));
  }
  window.addEventListener('hashchange', () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.closest('.flip-card[hidden]')) {
      selectGroup('tutti');
      target.scrollIntoView();
    }
  });
  const linkedCard = document.getElementById(location.hash.slice(1))?.closest('.flip-card');
  if (linkedCard) {
    selectGroup('tutti');
  } else {
    section.classList.add('awaiting-choice');
    for (const service of services) service.hidden = true;
  }
  filters.hidden = false;
}
