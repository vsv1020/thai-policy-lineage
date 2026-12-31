# SEO / GEO 日报 · 2026-12-31

站点 https://www.thaipolicy.com · 生成于 2026-12-31T08:06:30+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 1 个,建议 4 个。
- Google 收录(简体):已检查 1407 页,确认收录 1060 页(sitemap 里简体 1408 页)。
- Google 收录(繁体,单列):已检查 37 页,确认收录 28 页(sitemap 里繁体 37 页)。
- 近 7 天抓取:Googlebot 623 · Bingbot 1842 · 百度 406 · AI 爬虫 3796(其中成功取到页面 3509 次);来访:搜索 27 · AI 0。

## 待处理问题

- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🔵 建议** `gsc_hant_not_indexed` 已检查 37 个繁体页,9 页未被 Google 收录
  - 建议:优先检查有点击记录的繁体页。核对最近抓取日期、收录指令和简繁互链，观察 Google 选用的规范网址。
  - https://www.thaipolicy.com/zh-hant/p/guide/boi-faq.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/guide/boi-local-content.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20260715-139068.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139798.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139799.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139800.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139801.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139803.html(已找到 - 目前尚未建立索引)
  - ……共 9 项,完整列表见 latest.json
- **🔵 建议** `gsc_not_indexed` 已检查 1407 个简体页,347 页未被 Google 收录
  - 建议:「已发现-尚未编入索引」多为权重/内链不足:加内链、丰富内容;「已抓取-尚未编入索引」多为内容单薄或重复
  - https://www.thaipolicy.com/p/guide/boi-faq.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/guide/boi-local-content.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/environment.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/excise.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/th-boi-20260115-138447.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20260115-138449.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/th-boi-20260115-138450.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20261124-139724.html(已发现 - 尚未编入索引)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `low_ctr` 1 个页面曝光多但几乎没人点
  - 建议:改写这些页面的 <title> 与 description,把关键信息(谁、什么、何时生效)前置
  - https://www.thaipolicy.com/p/index.html(曝光 53,点击 0,排名 8)
- **🔵 建议** `never_crawled` 20+ 个落地页近 7 天未被搜索爬虫抓取
  - 建议:增加站内链接(首页、专题页、同领域推荐);新页面已通过 IndexNow 与 GSC sitemap 提交
  - /p/th-boi-20241010-136030.html
  - /p/th-boi-20241015-136054.html
  - /p/th-boi-20241101-136141.html
  - /p/th-boi-20241101-136142.html
  - /p/th-boi-20241118-136216.html
  - /p/th-boi-20241209-136276.html
  - /p/th-boi-20241209-136277.html
  - /p/th-boi-20241209-136278.html
  - ……共 20 项,完整列表见 latest.json

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 1445 (+40) |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 0  |
| Google 已确认收录(简体) | 1060 (+17) |
| Google 已检查(简体) | 1407 (+39) |
| Google 已确认收录(繁体) | 28  |
| Google 已检查(繁体) | 37  |
| Google 曝光(28 天) | 208 (+1) |
| Google 点击(28 天) | 3 (+1) |
| Google 日均曝光(近 7 天) | 9.6 (-1.1) |
| Google 日均曝光(之前 21 天) | 6.7 (+0.4) |
| Google 平均排名 | 7.6 (-0.1) |
| Bing 已收录 | 2612 (-131) |
| Bing 曝光 | 480  |
| Googlebot 抓取(7 天) | 623 (+3) |
| Bingbot 抓取(7 天) | 1842 (+24) |
| 百度蜘蛛抓取(7 天) | 406 (-43) |
| AI 爬虫抓取(7 天) | 3796 (-675) |
| 搜索爬虫成功取到页面(7 天) | 3152 (+26) |
| AI 爬虫成功取到页面(7 天) | 3509 (-673) |
| 简体落地页被搜索爬虫抓取占比 % | 37.2 (+0.8) |
| 繁体落地页数(sitemap) | 21  |
| 繁体落地页被搜索爬虫抓取数 | 12  |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 27 (+9) |
| AI 来源访问(7 天) | 0  |
| 今日 IndexNow 提交 | 42 (+2) |

## Google 每周曝光(近 90 天,按周一开始的自然周;GSC 数据晚 3 天)

| 周 | 天数 | 曝光 | 日均曝光 | 点击 |
|---|---|---|---|---|
| 2026-09-28 | 5 | 30 | 6.0 | 0 |
| 2026-10-05 | 7 | 65 | 9.3 | 0 |
| 2026-10-12 | 7 | 105 | 15.0 | 1 |
| 2026-10-19 | 7 | 129 | 18.4 | 1 |
| 2026-10-26 | 7 | 110 | 15.7 | 7 |
| 2026-11-02 | 7 | 58 | 8.3 | 3 |
| 2026-11-09 | 7 | 66 | 9.4 | 1 |
| 2026-11-16 | 7 | 129 | 18.4 | 5 |
| 2026-11-23 | 7 | 261 | 37.3 | 1 |
| 2026-11-30 | 7 | 32 | 4.6 | 0 |
| 2026-12-07 | 7 | 57 | 8.1 | 0 |
| 2026-12-14 | 7 | 43 | 6.1 | 0 |
| 2026-12-21 | 7 | 75 | 10.7 | 2 |
| 2026-12-28 | 1 | 7 | 7.0 | 1 |

## Google 重点页面的搜索表现

本期 2026-12-22 至 2026-12-28，上期从 2026-12-15 开始。两期各 7 天。零表示未返回曝光或点击记录，新上线的页面可能尚未覆盖完整周期。

| 页面 | 上期曝光 | 本期曝光 | 上期点击 | 本期点击 |
|---|---:|---:|---:|---:|
| /p/guide/boi-faq.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/guide/boi-faq.html | 0 | 0 | 0 | 0 |
| /p/guide/royal-gazette.html | 14 | 6 | 0 | 1 |
| /zh-hant/p/guide/royal-gazette.html | 0 | 0 | 0 | 0 |
| /p/guide/boi-local-content.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/guide/boi-local-content.html | 0 | 0 | 0 | 0 |
| /p/t/land-use.html | 0 | 6 | 0 | 0 |
| /zh-hant/p/t/land-use.html | 0 | 0 | 0 | 0 |
| /p/t/boi.html | 2 | 1 | 0 | 0 |
| /zh-hant/p/t/boi.html | 0 | 0 | 0 | 0 |
| /p/t/income-tax.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/t/income-tax.html | 0 | 0 | 0 | 0 |

## 未带外部来源域名的浏览

按访客当天的行为归类。当天另有来源或推广标记 35 次，有互动 2 次，短时密集浏览 0 次，其他多次浏览 172 次，仅一次 622 次。
短时密集指当天全部浏览集中在 10 秒内，至少 5 个不同路径，未记录来源或互动。仅供排查，仍计入总数。

## Google 主要入口（28 天，按点击排序）

| 页面 | 曝光 | 点击 | 平均排名 |
|---|---|---|---|
| /p/guide/royal-gazette.html | 21 | 1 | 6.0 |
| /p/t/industrial-standards.html | 3 | 1 | 1 |
| /p/th-gaz-20260210-double-cab.html | 2 | 1 | 1 |
| / | 11 | 0 | 4.7 |
| /about.html | 2 | 0 | 3.5 |
| /p/index.html | 53 | 0 | 8 |
| /p/t/boi.html | 3 | 0 | 1.7 |
| /p/t/energy.html | 1 | 0 | 6 |
| /p/t/ev-auto.html | 4 | 0 | 4.2 |
| /p/t/gsb-savings.html | 1 | 0 | 8 |
| /p/t/land-property.html | 2 | 0 | 1 |
| /p/t/land-use.html | 6 | 0 | 4.3 |
| /p/th-boi-20241209-136276.html | 1 | 0 | 20 |
| /p/th-boi-20250130-136475.html | 1 | 0 | 1 |
| /p/th-boi-20250131-136524.html | 1 | 0 | 3 |

## Google 搜索词(28 天)

| 搜索词 | 曝光 | 点击 | 排名 |
|---|---|---|---|
| gazette แปล | 1 | 0 | 71 |
| 明年三月 | 1 | 0 | 1 |
| 泰国入境收费 | 1 | 0 | 1 |
| 泰國供應鏈在地化 政策 | 3 | 0 | 80 |
| 開戶問題 | 1 | 0 | 1 |

## Google 收录状态分布(已检查的简体页)

- 已提交，且已编入索引:1060
- Google 无法识别此网址:182
- 已发现 - 尚未编入索引:101
- 被“noindex”标记排除了:50
- 已抓取 - 尚未编入索引:14

## Google 收录状态分布(已检查的繁体页,单列)

- 已提交並建立索引:28
- 已找到 - 目前尚未建立索引:5
- Google 無法辨識的網址:4

## Bing 搜索词

- 泰国皇家公报:曝光 22 · 点击 3
- 12 月 17 日消息，泰国海关厅披露，泰国内阁已于 12 月 16 日批准财政部提案，对废钢铁、废铜、废铝废料征收 50% 出口关税，为法定最高税率，临时实施一年，正式生效时间以《皇家公报》公告为准，不锈钢废料及其他金属废料不在征税范围。:曝光 15 · 点击 1
- 泰国皇家政府公报:曝光 8 · 点击 1
- 泰国政策:曝光 7 · 点击 1
- 泰国公文:曝光 6 · 点击 0
- 泰国政府公报:曝光 5 · 点击 0
- 清迈倡议:曝光 5 · 点击 0
- 泰国皇家公报网站:曝光 4 · 点击 0
- 清迈协议:曝光 4 · 点击 0
- 泰国政府公报网:曝光 4 · 点击 1

## 爬虫抓取(近 7 天)

| 爬虫 | 类型 | 次数 | 取到页面 | 不同地址数 | 最近 |
|---|---|---|---|---|---|
| Sogou | 搜索 | 2184 | 229 | 205 | 2026-12-31 |
| Bingbot | 搜索 | 1842 | 1774 | 1295 | 2026-12-31 |
| GPTBot | AI | 1662 | 1625 | 1657 | 2026-12-30 |
| OAI-SearchBot | AI | 1210 | 998 | 996 | 2026-12-31 |
| Amazonbot | AI | 635 | 634 | 634 | 2026-12-30 |
| Googlebot | 搜索 | 623 | 375 | 274 | 2026-12-31 |
| Applebot | 搜索 | 542 | 66 | 88 | 2026-12-30 |
| PetalBot | 搜索 | 483 | 482 | 466 | 2026-12-31 |
| Baiduspider | 搜索 | 406 | 75 | 101 | 2026-12-31 |
| YandexBot | 搜索 | 209 | 147 | 141 | 2026-12-31 |
| PerplexityBot | AI | 154 | 136 | 110 | 2026-12-30 |
| ChatGPT-User | AI | 96 | 96 | 58 | 2026-12-31 |
| Bytespider | AI | 19 | 2 | 13 | 2026-12-31 |
| Meta-AI | AI | 13 | 13 | 13 | 2026-12-27 |
| DuckAssistBot | AI | 4 | 2 | 3 | 2026-12-25 |
| DuckDuckBot | 搜索 | 4 | 2 | 3 | 2026-12-25 |
| Claude-User | AI | 3 | 3 | 3 | 2026-12-26 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-12-28 |

## AI 页面读取（近 7 天）

按 User-Agent 推断用途，只计返回 200 的网页请求。抓取记录无法证明曝光或引用。

| 用途 | 读取次数 | 不同地址 |
|---|---|---|
| AI 搜索 | 1136 | 1074 |
| 用户请求读取 | 99 | 61 |
| 其他 AI | 2274 | 2078 |

AI 搜索读取较多的页面

- /（8 次）
- /p/t/boi.html（7 次）
- /p/who/foreign_company.html（6 次）
- /p/who/foreign_investor.html（6 次）
- /index.html（5 次）
- /zh-hant/index.html（4 次）
- /p/th-cabx-20260602-2570.html（3 次）
- /p/th-cabx-20261222-2569.html（3 次）
- /p/week/2026-W52.html（3 次）
- /zh-hant/p/th-cabx-20261222-2571.html（3 次）

## 来访渠道(近 7 天)

- 搜索 · Bing:25
- 搜索 · Google:2

## GEO 实测(Perplexity)

本次没有取得有效回答，无法计算品牌提及率和引用率。
- ⚠️ 2027年在泰国建厂申请BOI，最低投资额是多少？土地和流动资金算吗？ —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:42 个 URL
- GSC sitemap:已存在
