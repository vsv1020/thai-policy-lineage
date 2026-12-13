/* 数据获取的唯一入口 —— 三级降级:
     ① 后端 API(有实时数据、可分面检索)
     ② data/site/*.json 静态导出(GitHub Pages,后端没部署时)
     ③ index.html 里的静态内容(连 JSON 都取不到时,页面不白屏)

   API 地址来源(按优先级):?api= 查询参数 → window.POLICY_API_BASE → 同源。
   探测只做一次(/api/health),避免每个数据文件都失败一遍。 */

(function () {
  const ENDPOINTS = {
    overview:   { api: 'overview',   file: 'data/site/policies.json' },
    trends:     { api: 'trends',     file: 'data/site/trends.json' },
    lineage:    { api: 'lineage',    file: 'data/site/lineage.json' },
    dimensions: { api: 'dimensions', file: 'data/site/dimensions.json' },
    morphology: { api: 'morphology', file: 'data/site/morphology.json' },
  };

  const API_BASE = (() => {
    const q = new URLSearchParams(location.search).get('api');
    if (q !== null) return q.replace(/\/$/, '');
    if (typeof window.POLICY_API_BASE === 'string') return window.POLICY_API_BASE.replace(/\/$/, '');
    return location.protocol.startsWith('http') ? '' : null;   // file:// 直接走静态
  })();

  window.DATA_MODE = 'static';   // 'api' | 'static' | 'inline'

  const _probe = (async () => {
    if (API_BASE === null) return false;
    try {
      const ctrl = new AbortController();
      const t = setTimeout(() => ctrl.abort(), 2500);
      const r = await fetch(`${API_BASE}/api/health`, { signal: ctrl.signal, cache: 'no-store' });
      clearTimeout(t);
      if (!r.ok) return false;
      window.DATA_MODE = 'api';
      return true;
    } catch { return false; }
  })();

  async function getData(name) {
    const ep = ENDPOINTS[name];
    if (!ep) throw new Error('未知数据源 ' + name);
    if (await _probe) {
      try {
        const r = await fetch(`${API_BASE}/api/${ep.api}`, { cache: 'no-store' });
        if (r.ok) return await r.json();
        console.warn(`[api] /${ep.api} → HTTP ${r.status},回退静态文件`);
      } catch (err) {
        console.warn(`[api] /${ep.api} 失败,回退静态文件:`, err.message);
      }
    }
    const r = await fetch(ep.file, { cache: 'no-store' });
    if (!r.ok) throw new Error(`${ep.file} → HTTP ${r.status}`);
    return await r.json();
  }

  // 静态站或检索接口故障时，搜索和详情共用一份快照。加载失败后允许重试。
  let snapshot;
  function getSnapshot() {
    if (!snapshot) {
      snapshot = fetch(ENDPOINTS.overview.file, { cache: 'no-cache' }).then(async r => {
        // 尚未导出快照的部署仍可从数据库读取政策。
        if (r.status === 404 && await _probe) {
          r = await fetch(`${API_BASE}/api/overview`, { cache: 'no-store' });
        }
        if (!r.ok) throw new Error('无法读取政策快照');
        const data = await r.json();
        if (!Array.isArray(data.policies)) throw new Error('未取得政策列表');
        return data;
      }).catch(err => { snapshot = null; throw err; });
    }
    return snapshot;
  }

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g,
    c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  /* 只在有内容时替换 —— 空字符串会把 HTML 兜底内容也擦掉 */
  function set(id, html) {
    const el = document.getElementById(id);
    if (el && html) el.innerHTML = html;
  }

  /* 每个维度下的样本量小字:数字都是真实计数,样本少时读者自己能判断分量 */
  function insufficientNote(d, what) {
    if (d.n == null) return '';
    return `<div class="mod-sub" style="margin:2px 0 10px">基于 ${esc(d.n)} 条${esc(what)}样本</div>`;
  }

  /* ready:探测完成后 resolve,值为是否走 API。
     调用方在读 window.DATA_MODE 之前必须先 await 它 —— 否则拿到的是探测前的初始值。 */
  window.PolicyData = { getData, getSnapshot, esc, set, insufficientNote, API_BASE, ENDPOINTS,
                        ready: () => _probe };
})();
