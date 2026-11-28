# SEO / GEO 日报 · 2026-11-29

站点 https://www.thaipolicy.com · 生成于 2026-11-29T03:14:33+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 1 个,建议 4 个。
- Google 收录(简体):已检查 1209 页,确认收录 791 页(sitemap 里简体 2795 页)。
- Google 收录(繁体,单列):已检查 179 页,确认收录 85 页(sitemap 里繁体 2795 页)。
- 近 7 天抓取:Googlebot 3228 · Bingbot 6250 · 百度 63 · AI 爬虫 7262(其中成功取到页面 7125 次);来访:搜索 7 · AI 2。

## 待处理问题

- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🔵 建议** `gsc_hant_not_indexed` 已检查 179 个繁体页,94 页未被 Google 收录
  - 建议:繁体页是简体页的字形转换,新上线时收录慢属正常;先看简体页的收录情况,不必为繁体页单独加内链或改内容
  - https://www.thaipolicy.com/zh-hant/(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/about.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/index.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/t/boi.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/t/data-protection.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/t/energy.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/t/environment.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/t/ev-auto.html(Google 無法辨識的網址)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `gsc_not_indexed` 已检查 1209 个简体页,418 页未被 Google 收录
  - 建议:「已发现-尚未编入索引」多为权重/内链不足:加内链、丰富内容;「已抓取-尚未编入索引」多为内容单薄或重复
  - https://www.thaipolicy.com/p/guide/royal-gazette.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/boi.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/data-protection.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/energy.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/environment.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/ev-auto.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/excise.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/financial-regulation.html(已发现 - 尚未编入索引)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `never_crawled` 20+ 个落地页近 7 天未被搜索爬虫抓取
  - 建议:增加站内链接(首页、专题页、同领域推荐);新页面已通过 IndexNow 与 GSC sitemap 提交
  - /p/th-boi-20241220-136325.html
  - /p/th-boi-20250102-136362.html
  - /p/th-boi-20250117-136471.html
  - /p/th-boi-20250204-136531.html
  - /p/th-boi-20250815-137310.html
  - /p/th-boi-20251017-138053.html
  - /p/th-boi-20251017-138054.html
  - /p/th-boi-20251114-138189.html
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `thin_content` 抽查的 40 页中有 1 页摘要只依据标题(内容单薄)
  - 建议:单薄页面难以获得排名与 AI 引用:给 enrich 增加读取公报 PDF 正文的步骤,生成有实质内容的摘要与要点
  - https://www.thaipolicy.com/p/th-cabx-20250121-asean-food-safety-regulatory-framework.html

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 5590 (+28) |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 1 (+1) |
| Google 已确认收录(简体) | 791 (+27) |
| Google 已检查(简体) | 1209 (+45) |
| Google 已确认收录(繁体) | 85 (+9) |
| Google 已检查(繁体) | 179 (+15) |
| Google 曝光(28 天) | 543 (-18) |
| Google 点击(28 天) | 13 (-1) |
| Google 平均排名 | 7.6 (-0.2) |
| Bing 已收录 | 3684 (+34) |
| Bing 曝光 | 251 (+58) |
| Googlebot 抓取(7 天) | 3228 (-2565) |
| Bingbot 抓取(7 天) | 6250 (+51) |
| 百度蜘蛛抓取(7 天) | 63  |
| AI 爬虫抓取(7 天) | 7262 (-6161) |
| 搜索爬虫成功取到页面(7 天) | 17215 (-2589) |
| AI 爬虫成功取到页面(7 天) | 7125 (-6165) |
| 简体落地页被搜索爬虫抓取占比 % | 93.1 (-3.4) |
| 繁体落地页数(sitemap) | 2649 (+14) |
| 繁体落地页被搜索爬虫抓取数 | 2633 (+11) |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 7 (-1) |
| AI 来源访问(7 天) | 2  |
| AI 实测引用本站(题) | 0  |
| 今日 IndexNow 提交 | 44 (+18) |

## Google 搜索词(28 天)

| 搜索词 | 曝光 | 点击 | 排名 |
|---|---|---|---|
| apex green industrial estate | 1 | 0 | 3 |
| dolwms.dol.go.th. 2 | 1 | 0 | 47 |
| pdf | 1 | 0 | 2 |
| royal thai government gazette | 1 | 0 | 10 |
| ขอไฟล์pdf | 1 | 0 | 6 |
| ไฟล์pdf | 1 | 0 | 4 |
| タイ boi 条件違反 | 1 | 0 | 18 |
| 普吉島 | 1 | 0 | 6 |
| 泰国皇家公报 | 1 | 0 | 6 |
| 泰國工業區 分佈 | 1 | 0 | 1 |
| 泰國變更土地用途 注意事項 | 1 | 0 | 65 |
| 泰國變更土地用途 申請 | 1 | 0 | 3 |
| 泰國變更土地用途 申請程序 | 10 | 0 | 34.3 |
| 泰國變更土地用途 限制 | 1 | 0 | 49 |
| 泰國電子產業 稅務優惠 | 4 | 0 | 63.8 |

## Google 收录状态分布(已检查的简体页)

- 已提交，且已编入索引:791
- Google 无法识别此网址:235
- 已发现 - 尚未编入索引:182
- 已抓取 - 尚未编入索引:1

## Google 收录状态分布(已检查的繁体页,单列)

- 已提交並建立索引:85
- 已找到 - 目前尚未建立索引:51
- Google 無法辨識的網址:42
- 已檢索 - 目前尚未建立索引:1

## Bing 搜索词

- 泰国皇家公报:曝光 7 · 点击 1
- 泰国皇家政府公报:曝光 6 · 点击 1
- 清迈倡议:曝光 5 · 点击 0
- 清迈协议:曝光 4 · 点击 0
- 泰国政府公报网:曝光 4 · 点击 1
- 泰国政府公报百度百科:曝光 4 · 点击 0
- 泰国央行:曝光 4 · 点击 0
- boi第sor.3/2569号公告:曝光 4 · 点击 0
- 泰國儲蓄銀行:曝光 4 · 点击 1
- 泰國政府儲蓄銀行發布公告:曝光 4 · 点击 0

## 爬虫抓取(近 7 天)

| 爬虫 | 类型 | 次数 | 取到页面 | 不同地址数 | 最近 |
|---|---|---|---|---|---|
| Bingbot | 搜索 | 6250 | 6153 | 2676 | 2026-11-29 |
| ClaudeBot | AI | 5437 | 5408 | 5431 | 2026-11-25 |
| PetalBot | 搜索 | 5317 | 5296 | 4477 | 2026-11-29 |
| Applebot | 搜索 | 4736 | 3062 | 3082 | 2026-11-29 |
| Googlebot | 搜索 | 3228 | 2639 | 1843 | 2026-11-29 |
| OAI-SearchBot | AI | 1638 | 1586 | 1599 | 2026-11-29 |
| GPTBot | AI | 95 | 69 | 88 | 2026-11-28 |
| Baiduspider | 搜索 | 63 | 12 | 33 | 2026-11-26 |
| YandexBot | 搜索 | 59 | 51 | 51 | 2026-11-28 |
| ChatGPT-User | AI | 46 | 46 | 40 | 2026-11-29 |
| Meta-AI | AI | 36 | 12 | 23 | 2026-11-28 |
| PerplexityBot | AI | 9 | 4 | 5 | 2026-11-28 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-11-28 |
| Bytespider | AI | 1 | 0 | 1 | 2026-11-28 |
| Sogou | 搜索 | 1 | 0 | 1 | 2026-11-27 |

## 来访渠道(近 7 天)

- 搜索 · Bing:6
- 搜索 · Google:1
- AI · ChatGPT:2

## GEO 实测(Perplexity)

- ⚠️ 泰国免签停留期最近有什么调整?内阁决议和公报是否一致? —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:44 个 URL
- GSC sitemap:已存在
