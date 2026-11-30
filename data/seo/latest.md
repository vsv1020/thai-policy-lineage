# SEO / GEO 日报 · 2026-12-01

站点 https://www.thaipolicy.com · 生成于 2026-12-01T03:14:27+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 2 个,建议 3 个。
- Google 收录(简体):已检查 1299 页,确认收录 850 页(sitemap 里简体 2795 页)。
- Google 收录(繁体,单列):已检查 209 页,确认收录 105 页(sitemap 里繁体 2795 页)。
- 近 7 天抓取:Googlebot 979 · Bingbot 7108 · 百度 63 · AI 爬虫 1963(其中成功取到页面 1808 次);来访:搜索 3 · AI 2。

## 待处理问题

- **🟠 需处理** `crawl_errors` 爬虫近两天遇到 3 个报错路径
  - 建议:404 通常是删掉的旧页面(可在 nginx 加 301)或错误链接;5xx 查服务器日志
  - 404 /zh-hant/p/th-cabx-20260915-2570.html(Applebot,最近 2026-11-30)
  - 404 /zh-hant/p/week/2025-W32.html(Applebot,最近 2026-11-30)
  - 404 /zh-hant/p/week/2026-W44.html(Applebot,最近 2026-11-30)
- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🔵 建议** `gsc_hant_not_indexed` 已检查 209 个繁体页,104 页未被 Google 收录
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
- **🔵 建议** `gsc_not_indexed` 已检查 1299 个简体页,449 页未被 Google 收录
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
  - /p/th-boi-20241015-136054.html
  - /p/th-boi-20241118-136216.html
  - /p/th-boi-20241125-136239.html
  - /p/th-boi-20241220-136328.html
  - /p/th-boi-20250117-136468.html
  - /p/th-boi-20250117-136471.html
  - /p/th-boi-20250131-136524.html
  - /p/th-boi-20250204-136531.html
  - ……共 20 项,完整列表见 latest.json

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 5590  |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 0  |
| Google 已确认收录(简体) | 850 (+34) |
| Google 已检查(简体) | 1299 (+45) |
| Google 已确认收录(繁体) | 105 (+13) |
| Google 已检查(繁体) | 209 (+15) |
| Google 曝光(28 天) | 523 (-11) |
| Google 点击(28 天) | 12 (-1) |
| Google 平均排名 | 7.8 (+0.1) |
| Bing 已收录 | 3896 (+93) |
| Bing 曝光 | 251  |
| Googlebot 抓取(7 天) | 979 (-366) |
| Bingbot 抓取(7 天) | 7108 (+481) |
| 百度蜘蛛抓取(7 天) | 63  |
| AI 爬虫抓取(7 天) | 1963 (+6) |
| 搜索爬虫成功取到页面(7 天) | 15605 (-36) |
| AI 爬虫成功取到页面(7 天) | 1808 (-3) |
| 简体落地页被搜索爬虫抓取占比 % | 85.0 (-5.8) |
| 繁体落地页数(sitemap) | 2649  |
| 繁体落地页被搜索爬虫抓取数 | 2648 (+17) |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 3 (-2) |
| AI 来源访问(7 天) | 2  |
| AI 实测引用本站(题) | 0  |
| 今日 IndexNow 提交 | 0  |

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

- 已提交，且已编入索引:850
- Google 无法识别此网址:242
- 已发现 - 尚未编入索引:206
- 已抓取 - 尚未编入索引:1

## Google 收录状态分布(已检查的繁体页,单列)

- 已提交並建立索引:105
- 已找到 - 目前尚未建立索引:58
- Google 無法辨識的網址:45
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
| Bingbot | 搜索 | 7108 | 7054 | 2589 | 2026-12-01 |
| Applebot | 搜索 | 5803 | 4396 | 4428 | 2026-12-01 |
| PetalBot | 搜索 | 3473 | 3458 | 3066 | 2026-11-30 |
| OAI-SearchBot | AI | 1758 | 1693 | 1702 | 2026-12-01 |
| Googlebot | 搜索 | 979 | 656 | 435 | 2026-12-01 |
| GPTBot | AI | 65 | 39 | 59 | 2026-11-30 |
| ChatGPT-User | AI | 64 | 64 | 53 | 2026-11-30 |
| Baiduspider | 搜索 | 63 | 12 | 33 | 2026-11-26 |
| Meta-AI | AI | 56 | 5 | 19 | 2026-11-30 |
| Sogou | 搜索 | 41 | 4 | 22 | 2026-11-30 |
| YandexBot | 搜索 | 29 | 23 | 25 | 2026-11-29 |
| ClaudeBot | AI | 10 | 4 | 6 | 2026-11-25 |
| PerplexityBot | AI | 7 | 3 | 4 | 2026-11-28 |
| Bytespider | AI | 3 | 0 | 1 | 2026-11-30 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-11-28 |

## 来访渠道(近 7 天)

- 搜索 · Bing:2
- 搜索 · Google:1
- AI · ChatGPT:2

## GEO 实测(Perplexity)

- ⚠️ 泰国免签停留期最近有什么调整?内阁决议和公报是否一致? —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:0 个 URL
- GSC sitemap:已存在
