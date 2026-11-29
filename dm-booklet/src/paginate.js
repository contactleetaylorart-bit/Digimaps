// Lays the hidden #src chapters out into fixed A4 pages with two (or one) columns,
// then numbers pages and fills the contents and index. Sets window.__paginated when done.
(function(){
  const out = document.getElementById('pages');
  const tpl = document.getElementById('page-tpl');
  const chapters = [...document.querySelectorAll('#src > .chapter')];
  let pageNo = 0;

  function newPage(ch, opener){
    const p = tpl.content.firstElementChild.cloneNode(true);
    p.dataset.chapter = ch.dataset.title || '';
    if (ch.dataset.pageClass) p.classList.add(...ch.dataset.pageClass.split(' '));
    if (ch.dataset.tabColor){
      const t = p.querySelector('.tab'); t.style.background = ch.dataset.tabColor;
      t.style.top = (20 + (+ch.dataset.tabIndex) * 37) + 'mm';
      t.querySelector('span').textContent = ch.dataset.tab;
    } else p.querySelector('.tab').remove();
    p.querySelector('.foot .l').textContent = ch.dataset.title || '';
    const body = p.querySelector('.body');
    if (opener){ const o = ch.querySelector(':scope > .opener'); if (o) body.prepend(o.cloneNode(true)); }
    const cols = p.querySelector('.cols');
    if (ch.dataset.mode === 'one'){ cols.classList.add('one'); cols.lastElementChild.remove(); }
    if (ch.dataset.mode === 'raw'){ cols.remove(); const r = ch.querySelector(':scope > .raw-page'); body.append(r.cloneNode(true)); }
    out.append(p);
    return [...p.querySelectorAll('.col')];
  }
  const over = c => c.scrollHeight > c.clientHeight + 1;

  for (const ch of chapters){
    let cols = newPage(ch, true), ci = 0;
    if (ch.dataset.mode === 'raw') continue;
    const blocks = [...ch.children].filter(b => !b.classList.contains('opener'));
    let lastTbl = null;
    const advance = () => { ci++; if (ci >= cols.length){ cols = newPage(ch, false); ci = 0; } };
    for (let i = 0; i < blocks.length; i++){
      if (blocks[i].classList.contains('pagebreak')){ cols = newPage(ch, false); ci = 0; continue; }
      // a keep-with-next block travels with the block after it
      const group = [blocks[i].cloneNode(true)];
      while (blocks[i].classList.contains('kwn') && i + 1 < blocks.length){ i++; group.push(blocks[i].cloneNode(true)); }
      const put = () => group.forEach(b => cols[ci].append(b));
      const take = () => group.forEach(b => b.remove());
      put();
      if (over(cols[ci])){
        take(); advance();
        const t = group[0].dataset.tbl;
        if (t && group[0].classList.contains('row')){
          const h = ch.querySelector(`.tblhead[data-tblhead="${t}"]`).cloneNode(true);
          h.classList.add('cont'); h.classList.remove('kwn'); cols[ci].append(h);
        }
        put();
      }
    }
  }

  // number pages, record where anchors landed
  const pages = [...out.querySelectorAll('.page')];
  const where = {};
  pages.forEach((p, n) => {
    const num = n + 1;
    const pn = p.querySelector('.foot .pn'); if (pn) pn.textContent = num;
    if (p.classList.contains('nofoot')) p.querySelector('.foot')?.remove();
    p.querySelectorAll('[data-anchor]').forEach(a => { if (!(a.dataset.anchor in where)) where[a.dataset.anchor] = num; });
    p.querySelectorAll('[data-index]').forEach(a => a.dataset.index.split(';').forEach(k => {
      k = k.trim(); (where['idx:' + k] ||= new Set()).add(num); }));
  });
  document.querySelectorAll('.pg[data-ref]').forEach(e => e.textContent = where[e.dataset.ref] ?? '?');
  // index
  const idx = document.getElementById('index-list');
  if (idx){
    const keys = Object.keys(where).filter(k => k.startsWith('idx:')).map(k => k.slice(4))
      .sort((a, b) => a.localeCompare(b));
    let letter = '';
    for (const k of keys){
      const L = k[0].toUpperCase();
      if (L !== letter){ letter = L; const d = document.createElement('div'); d.className = 'idx-letter'; d.textContent = L; idx.append(d); }
      const pgs = [...where['idx:' + k]].sort((a, b) => a - b);
      const d = document.createElement('div'); d.className = 'idx';
      d.innerHTML = `<span>${k}</span><span class="dots"></span><span class="pg">${pgs.join(', ')}</span>`;
      idx.append(d);
    }
  }
  document.getElementById('src').remove();
  window.__paginated = { pages: pages.length };
})();
