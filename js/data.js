/* 首页正文由 app.export 写入 HTML。这里只补充订阅、专题、同名系列和趋势。 */
const { getData, esc, set } = window.PolicyData;
function cut(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, n) + '…' : s; }

/* ── 演进脉络:议题可切换 ── */
function lineageChain(issue) {
  return issue.stages.map(s => `<div class="ln-item${s.milestone ? ' milestone' : ''}">
    <div class="ln-stage">${esc(s.stage)}</div>
    <div class="ln-card"${s.uid ? '' : ' style="border-style:dashed"'}>
      <div class="ln-title">${s.uid
        ? `<a href="p/${esc(String(s.uid).toLowerCase())}.html">${esc(s.title)}</a>`
        : esc(s.title)}</div>
      ${s.meta ? `<div class="ln-meta">${esc(s.meta)}</div>` : ''}
      ${s.note ? `<div class="ln-note">${esc(s.note)}</div>` : ''}
    </div></div>`).join('');
}

function renderLineage(data) {
  const issues = (data.issues || []).filter(i => i.stages && i.stages.length);
  if (!issues.length) {
    // 议题必须挂在已考证的官方文件上;还没有时明说,不留旧的占位内容
    set('lineage-sub', '把同一议题的草案、决议、公报、修订,以及同一标题先后刊登的公告串成一条可追溯的链。');
    set('lineage-picker', ' ');
    set('lineage', '<div class="reading">暂无可展示的议题脉络:每个议题至少要关联一份带官方原文(泰国政府网站)的文件才会在这里出现。'
      + '随着公报每日入库与翻译,议题会陆续上线。</div>');
    return;
  }
  let current = issues[0].issue_id;
  const draw = () => {
    const it = issues.find(i => i.issue_id === current) || issues[0];
    set('lineage-picker', issues.map(i =>
      `<div class="facet" data-issue="${esc(i.issue_id)}"${i.issue_id === current
        ? ' style="border-color:var(--seal);color:var(--seal)"' : ''}>${i.kind === 'series' ? '<span style="color:var(--muted)">同名系列 · </span>' : ''}${esc(cut(i.title_zh, 36))}
       <span style="color:var(--muted)">${i.stages.length}</span></div>`).join(''));
    set('lineage-sub', `${it.kind === 'series' ? '同名系列' : '当前议题'}:<b>${esc(it.title_zh)}</b> · ${esc(it.summary_zh)}`
      + (it.watch ? ` <span style="color:var(--muted)">前瞻:${esc(it.watch)}</span>` : ''));
    set('lineage', lineageChain(it));
    document.querySelectorAll('#lineage-picker .facet').forEach(el =>
      el.addEventListener('click', () => { current = el.dataset.issue; draw(); }));
  };
  draw();
}

/* 专题汇总卡片:配置专题 + 影响对象页(由 app.export 生成 data/site/collections.json) */
fetch('data/site/collections.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(c => {
  if (!c) return;
  const row = x => `<a class="cov-row" href="${esc(x.href)}"><span>${esc(x.zh)}</span><b>${x.n} 条</b></a>`;
  set('collections', (c.topics || []).map(row).join('')
    + ((c.who || []).length ? `<details class="sub-more"><summary>按影响对象查看</summary>${c.who.map(row).join('')}</details>` : '')
    || '<div class="mod-sub">请从政策目录查找专题。</div>');
}).catch(() => set('collections', '<div class="mod-sub">请从政策目录查找专题。</div>'));

/* 订阅卡片:全站 RSS、按领域 RSS、Telegram 频道(配置了才显示)、按周汇总 */
fetch('data/site/subscribe.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(sub => {
  if (!sub) return;
  const feeds = (sub.feeds || []).map(f => `<a href="${esc(f.href)}">${esc(f.zh)}</a>`).join(' · ');
  const weeks = (sub.weeks || []).map(w =>
    `<a class="cov-row" href="${esc(w.href)}"><span>${esc(w.from.slice(5))} 至 ${esc(w.to.slice(5))}</span><b>${w.n} 条</b></a>`).join('');
  set('subscribe',
    (sub.telegram_channel_url
      ? `<a class="btn-solid sub-tg" href="${esc(sub.telegram_channel_url)}" target="_blank" rel="noopener">Telegram 频道 · 新政策推送</a>` : '')
    + `<div class="sub-line"><a href="feed.xml">RSS 订阅全站更新</a></div>`
    + (feeds ? `<details class="sub-more"><summary>按领域订阅 RSS</summary><div>${feeds}</div></details>` : '')
    + (weeks ? `<div class="mod-sub" style="margin-top:10px">按周汇总(按文件日期)</div>${weeks}`
      + `<div style="margin-top:6px;font-size:12.5px"><a href="p/week/index.html">全部周汇总 →</a></div>` : ''));
}).catch(() => { /* 订阅卡片保留静态的 RSS 链接 */ });

getData('trends').then(t => {
  window.TRENDS = t;
  set('trends-sub', `基于库内 <b>${t.total_documents}</b> 条政策聚合 · 数据截至 <b>${t.data_through}</b>`
    + (t.gazette_through ? ` · 泰国官方公报数据集目前更新至 ${t.gazette_through}` : ''));
  // 允许直接打开 #trends,等图表库和数据都加载后再绘图。
  if (document.getElementById('v-trends')?.classList.contains('active')) initCharts();
}).catch(err => console.warn('[trends] 未加载:', err.message));

getData('lineage').then(renderLineage)
  .catch(err => console.warn('[lineage] 未加载,脉络页保留静态内容:', err.message));
