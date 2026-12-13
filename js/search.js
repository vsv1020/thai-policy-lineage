/* 找政策：默认只请求命中的列表，静态站或服务不可用时在浏览器检索。
   地址栏 #search?q=…&domain=…&party=…&form=… 可分享、可回退。 */

(function () {
  const { esc, set, ready, API_BASE, getSnapshot } = window.PolicyData;
  const state = { q: '', domain: '', party: '', form: '' };
  const MAX_ROWS = 300;
  let localData, currentRequest, debounce;
  let lastTracked = '', lastKey = '', facetKey = '';

  // BOI 官网文件名用 sor / por 表示泰文文号的 ส / ป。保留前缀，避免同号文件混在一起。
  const norm = s => String(s == null ? '' : s).toLowerCase()
    .replace(/\b(sor|por)\.?\s*(?=\d+\/\d{4})/g, (_, p) => p === 'sor' ? 'ส.' : 'ป.');
  function termsFor(q) {
    const text = norm(q);
    const number = text.match(/^(boi)?\s*第?\s*([สป]\.\d+\/\d{4})\s*(?:号|號)?(?:公告)?$/);
    return (number ? number.slice(1) : text.split(/\s+/)).filter(Boolean);
  }
  const hay = p => norm([p.title_zh, p.title_th, p.summary_zh, (p.key_points || []).join(' '),
    p.doc_no, p.org].join(' '));

  function matches(p, terms) {
    if (state.domain && p.domain !== state.domain) return false;
    if (state.party && !(p.parties || []).some(x => x.id === state.party)) return false;
    if (state.form && p.legal_form !== state.form) return false;
    if (!terms.length) return true;
    const h = p._hay || (p._hay = hay(p));
    return terms.every(t => h.includes(t));
  }

  function row(p) {
    const hasPoints = p.has_points ?? Boolean((p.key_points || []).length);
    const parties = (p.parties || []).slice(0, 2).map(x => `<span class="party ${esc(x.stance)}">${esc(x.label)}</span>`).join('');
    return `<div class="lib-row" onclick="openDetail('${esc(p.uid)}')" style="cursor:pointer">
      <span class="lib-date">${esc(p.date)}</span>
      <div><div class="lib-title">${esc(p.title_zh)}</div>
        <div class="lib-sub"><span class="chip ${esc(p.domain)}">${esc(p.domain_label)}</span>${parties}</div></div>
      <span class="pill ${hasPoints ? 'st-active' : 'st-draft'}">${hasPoints ? '✓ 有要点' : '仅据标题'}</span>
    </div>`;
  }

  function options(list, cur, all) {
    return [`<option value="">${esc(all)}</option>`].concat(list.map(([v, t]) =>
      `<option value="${esc(v)}"${v === cur ? ' selected' : ''}>${esc(t)}</option>`)).join('');
  }

  function localFacets(policies) {
    const domain = {}, party = {}, form = {};
    policies.forEach(p => {
      if (p.domain) domain[p.domain] = p.domain_label;
      (p.parties || []).forEach(x => party[x.id] = x.label);
      if (p.legal_form) form[p.legal_form] = p.legal_form;
    });
    return { domain, party, form };
  }

  function drawFacets({ domain: doms, party: parties, form: forms }) {
    const key = JSON.stringify([doms, parties, forms]);
    if (key === facetKey) {
      document.querySelectorAll('#facets select').forEach(el => { el.value = state[el.dataset.key]; });
      return;
    }
    facetKey = key;
    const sorted = m => Object.entries(m).sort((a, b) => String(a[1]).localeCompare(String(b[1]), 'zh'));
    set('facets',
      `<label class="facet">领域 <select data-key="domain">${options(sorted(doms), state.domain, '全部')}</select></label>`
      + `<label class="facet">影响对象 <select data-key="party">${options(sorted(parties), state.party, '全部')}</select></label>`
      + `<label class="facet">法律形式 <select data-key="form">${options(sorted(forms), state.form, '全部')}</select></label>`
      + `<button type="button" class="facet facet-reset" id="facet-reset">清空条件</button>`);
    document.querySelectorAll('#facets select').forEach(el =>
      el.addEventListener('change', () => { state[el.dataset.key] = el.value; run(true); }));
    const r = document.getElementById('facet-reset');
    if (r) r.addEventListener('click', () => {
      clearTimeout(debounce);
      Object.assign(state, { q: '', domain: '', party: '', form: '' });
      if (sq) sq.value = '';
      run(true);
    });
  }

  function syncHash() {
    // 数据返回时读者可能已切走。
    const v = document.getElementById('v-search');
    if (!v || !v.classList.contains('active')) return;
    const p = new URLSearchParams();
    Object.entries(state).forEach(([k, v]) => { if (v) p.set(k, v); });
    const h = '#search' + (p.toString() ? '?' + p : '');
    if (location.hash !== h) history.replaceState(null, '', h);
  }

  async function search(signal) {
    const terms = termsFor(state.q);
    // 检索词只发给本站或站点配置的 API，不发给地址栏临时指定的第三方。
    if (!localData && await ready() && !signal.aborted &&
        (!API_BASE || API_BASE === window.POLICY_API_BASE)) {
      const ctrl = new AbortController();
      const cancel = () => ctrl.abort();
      signal.addEventListener('abort', cancel, { once: true });
      const timer = setTimeout(cancel, 4000);
      try {
        const response = await fetch(`${API_BASE}/api/search`, {
          method: 'POST', signal: ctrl.signal, headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ ...state, q: terms.join(' ') }),
        });
        if (response.ok) {
          const data = await response.json();
          if (Array.isArray(data.items) && data.facets) return data;
        }
      } catch (err) {
        if (signal.aborted) throw err;
      } finally {
        clearTimeout(timer);
        signal.removeEventListener('abort', cancel);
      }
    }
    if (signal.aborted) return;
    if (!localData) {
      const { policies, stats } = await getSnapshot();
      localData = { policies, stats, facets: localFacets(policies) };
    }
    const { policies: P, stats, facets } = localData;
    // 排序:标题命中 > 其他字段命中;再有要点 > 日期倒序 > uid
    const titleHit = p => terms.length && terms.every(t => norm(p.title_zh + ' ' + p.title_th).includes(t)) ? 0 : 1;
    const hits = P.filter(p => matches(p, terms)).map(p => [titleHit(p), (p.key_points || []).length ? 0 : 1, p])
      .sort((a, b) => a[0] - b[0] || a[1] - b[1] || String(b[2].date).localeCompare(String(a[2].date))
        || String(a[2].uid).localeCompare(String(b[2].uid)))
      .map(x => x[2]);
    return { items: hits.slice(0, MAX_ROWS), total: hits.length, stats, facets };
  }

  function render({ items, total, stats: st, facets }, track) {
    drawFacets(facets);
    const cond = [state.q && `含「${esc(state.q)}」`,
      state.domain && esc(facets.domain[state.domain]),
      state.party && esc(facets.party[state.party]),
      esc(state.form)].filter(Boolean).join(' · ');
    set('lib-count', `找到 <b>${total}</b> 条${cond ? ',' + cond : ''}`
      + (total > items.length ? `(显示前 ${items.length} 条)` : ''));
    set('lib', total ? items.map(row).join('')
      : `<div class="lib-row"><div class="empty-hint">没有找到${state.q ? `包含「${esc(state.q)}」的` : '符合条件的'}政策。`
        + `试试更短的词(如 土地、进口、利率),或按领域浏览。本站目前收录 ${st.total} 条,文件日期到 ${esc(st.date_to || '—')}。</div></div>`);
    if (track && state.q && state.q !== lastTracked && window.PolicyTrack) {
      lastTracked = state.q;
      PolicyTrack.search(state.q, total);
    }
  }

  function parseHash() {
    const m = location.hash.match(/^#search(?:\?(.*))?$/);
    if (!m) return null;
    const p = new URLSearchParams(m[1] || '');
    return { q: p.get('q') || '', domain: p.get('domain') || '', party: p.get('party') || '', form: p.get('form') || '' };
  }

  function open(params) {
    clearTimeout(debounce);
    Object.assign(state, { q: '', domain: '', party: '', form: '' }, params);
    if (sq) sq.value = state.q;
    go('search');
  }

  function load() {
    syncHash();
    if (lastKey !== JSON.stringify(state)) run(true);
  }

  async function run(track) {
    syncHash();
    lastKey = JSON.stringify(state);
    if (currentRequest) currentRequest.abort();
    currentRequest = new AbortController();
    const { signal } = currentRequest;
    set('lib-count', '正在检索…');
    set('lib', ' ');
    try {
      const results = await search(signal);
      if (!signal.aborted) render(results, track);
    } catch (err) {
      if (signal.aborted) return;
      lastKey = '';
      set('lib-count', '检索数据暂时无法加载，请重试。');
      set('lib', '<div class="lib-row"><button class="facet" id="retry-search">重新加载</button>'
        + '<a href="p/index.html">查看全部政策目录 →</a></div>');
      document.getElementById('retry-search').addEventListener('click', load);
    }
  }

  // 回车或按钮立即执行，输入时 300ms 防抖。
  const form = document.getElementById('search-form');
  const sq = document.getElementById('sq');
  function submit(track) {
    clearTimeout(debounce);
    state.q = sq.value.trim();
    run(track);
  }
  if (form) form.addEventListener('submit', e => { e.preventDefault(); submit(true); });
  if (sq) sq.addEventListener('input', e => {
    clearTimeout(debounce);
    if (!e.isComposing) debounce = setTimeout(() => submit(false), 300);
  });

  const home = document.getElementById('home-search');
  if (home) home.addEventListener('submit', e => {
    e.preventDefault(); open({ q: document.getElementById('home-q').value.trim() });
  });
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-domain]');
    if (b && b.classList.contains('dom-btn') && !e.ctrlKey && !e.metaKey && !e.shiftKey) {
      e.preventDefault(); open({ domain: b.dataset.domain });
    }
  });
  window.addEventListener('hashchange', () => { const h = parseHash(); if (h) open(h); });
  window.PolicySearch = { open, load };
  const initial = parseHash();
  if (initial) open(initial);

})();
