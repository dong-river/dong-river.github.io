(() => {
  const papers = [...document.querySelectorAll('.publication')];
  const tags = [...document.querySelectorAll('.topic-tag')];
  const results = document.getElementById('results');
  let active = '';
  function filterBy(topic) {
    active = topic;
    let n = 0;
    for (const tag of tags) {
      const selected = tag.dataset.topic === active;
      tag.setAttribute('aria-pressed',String(selected));
      tag.title = selected ? 'Show all publications' : 'Filter by ' + tag.textContent;
    }
    for (const paper of papers) {
      paper.hidden = !!active && !paper.querySelector('.topic-tag[aria-pressed="true"]');
      if (!paper.hidden) n++;
    }
    results.textContent = n+(n===1?' publication shown':' publications shown');
  }
  for (const tag of tags) {
    tag.disabled = false;
    tag.title = 'Filter by '+tag.textContent;
    tag.addEventListener('click', () => {
      filterBy(tag.dataset.topic === active ? '' : tag.dataset.topic);
      if (active) document.getElementById('publications').scrollIntoView({block:'start'});
      else tag.scrollIntoView({block:'nearest'});
    });
  }
  document.getElementById('publications').addEventListener('keydown', event => {
    if (active && event.key === 'Escape') {
      filterBy('');
      event.target.scrollIntoView({block:'nearest'});
    }
  });

  // Only update a complete set of counts from the existing public data branch.
  const badges = [...document.querySelectorAll('a.pub-scholar')];
  let latest = '2026-12-25';
  const feed = 'https://raw.githubusercontent.com/dong-river/dong-river.github.io/scholar-counts/counts.json';
  async function updateCounts() {
    try {
      const response = await fetch(feed,{cache:'no-cache',credentials:'omit',referrerPolicy:'no-referrer'});
      if (!response.ok) return;
      const {as_of,counts} = await response.json();
      if (!/^\d{4}-\d\d-\d\d$/.test(as_of) || as_of < latest || as_of > new Date().toISOString().slice(0,10)) return;
      const values = badges.map(b=>counts[b.dataset.paper]);
      if (values.length!==6 || !values.every(n => Number.isSafeInteger(n) && n>0 && n<100000000)) return;
      badges.forEach((badge,i) => {
        const value = values[i];
        badge.querySelector('span').textContent = String(value);
        badge.title = value+(value===1?' citation':' citations')+' on Google Scholar · Open arXiv';
        badge.setAttribute('aria-label',badge.title+' · '+badge.dataset.paper);
      });
      latest = as_of;
    } catch { /* Keep embedded values when offline. */ }
  }
  if (/^https?:$/.test(location.protocol)) {
    updateCounts();
    setInterval(updateCounts,86400000);
  }
})();
