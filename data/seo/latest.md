# SEO / GEO 日报 · 2026-12-22

站点 https://www.thaipolicy.com · 生成于 2026-12-22T03:14:27+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 2 个,建议 3 个。
- Google 收录(简体):已检查 1048 页,确认收录 858 页(sitemap 里简体 1048 页)。
- Google 收录(繁体,单列):已检查 37 页,确认收录 28 页(sitemap 里繁体 37 页)。
- 近 7 天抓取:Googlebot 507 · Bingbot 1616 · 百度 699 · AI 爬虫 2440(其中成功取到页面 1241 次);来访:搜索 13 · AI 0。

## 待处理问题

- **🟠 需处理** `crawl_errors` 爬虫近两天遇到 6 个报错路径
  - 建议:404 通常是删掉的旧页面(可在 nginx 加 301)或错误链接;5xx 查服务器日志
  - 404 /p/th-boi-20261214-139799.html((Amazonbot,最近 2026-12-21)
  - 404 /p/th-boi-20261214-139801.html((Amazonbot,最近 2026-12-21)
  - 404 /p/th-boi-20261214-139802.html((Amazonbot,最近 2026-12-21)
  - 404 /p/th-cabx-20261208-20601fc3fc.html((Amazonbot,最近 2026-12-21)
  - 404 /p/th-cabx-20261215-d0e871ead4.html((Amazonbot,最近 2026-12-22)
  - 404 /p/th-cabx-20261215-f162f396f6.html((Amazonbot,最近 2026-12-21)
- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🔵 建议** `gsc_hant_not_indexed` 已检查 37 个繁体页,9 页未被 Google 收录
  - 建议:优先检查有点击记录的繁体页。核对最近抓取日期、收录指令和简繁互链，观察 Google 选用的规范网址。
  - https://www.thaipolicy.com/zh-hant/p/guide/boi-faq.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/guide/boi-local-content.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20260715-139068.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139798.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139799.html(已找到 - 目前尚未建立索引)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139800.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139801.html(Google 無法辨識的網址)
  - https://www.thaipolicy.com/zh-hant/p/th-boi-20261214-139803.html(已找到 - 目前尚未建立索引)
  - ……共 9 项,完整列表见 latest.json
- **🔵 建议** `gsc_not_indexed` 已检查 1048 个简体页,190 页未被 Google 收录
  - 建议:「已发现-尚未编入索引」多为权重/内链不足:加内链、丰富内容;「已抓取-尚未编入索引」多为内容单薄或重复
  - https://www.thaipolicy.com/p/guide/boi-faq.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/guide/boi-local-content.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/environment.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/excise.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/th-boi-20260115-138447.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20260115-138449.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/th-boi-20260115-138450.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20261214-139798.html(Google 无法识别此网址)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `never_crawled` 20+ 个落地页近 7 天未被搜索爬虫抓取
  - 建议:增加站内链接(首页、专题页、同领域推荐);新页面已通过 IndexNow 与 GSC sitemap 提交
  - /p/th-boi-20241010-136030.html
  - /p/th-boi-20241025-136110.html
  - /p/th-boi-20241101-136141.html
  - /p/th-boi-20241101-136142.html
  - /p/th-boi-20241104-136149.html
  - /p/th-boi-20241125-136238.html
  - /p/th-boi-20241125-136239.html
  - /p/th-boi-20241209-136277.html
  - ……共 20 项,完整列表见 latest.json

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 1085 (+40) |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 0  |
| Google 已确认收录(简体) | 858 (+22) |
| Google 已检查(简体) | 1048 (+40) |
| Google 已确认收录(繁体) | 28  |
| Google 已检查(繁体) | 37  |
| Google 曝光(28 天) | 426 (-12) |
| Google 点击(28 天) | 2 (-2) |
| Google 日均曝光(近 7 天) | 5.7 (+0.4) |
| Google 日均曝光(之前 21 天) | 18.4 (-0.7) |
| Google 平均排名 | 7.6 (-0.4) |
| Bing 已收录 | 3150 (-72) |
| Bing 曝光 | 400  |
| Googlebot 抓取(7 天) | 507 (-5) |
| Bingbot 抓取(7 天) | 1616 (-22) |
| 百度蜘蛛抓取(7 天) | 699 (+168) |
| AI 爬虫抓取(7 天) | 2440 (-3007) |
| 搜索爬虫成功取到页面(7 天) | 2615 (-71) |
| AI 爬虫成功取到页面(7 天) | 1241 (-458) |
| 简体落地页被搜索爬虫抓取占比 % | 30.4 (+0.3) |
| 繁体落地页数(sitemap) | 21  |
| 繁体落地页被搜索爬虫抓取数 | 14 (-3) |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 13 (+5) |
| AI 来源访问(7 天) | 0 (-1) |
| 今日 IndexNow 提交 | 0  |

## Google 每周曝光(近 90 天,按周一开始的自然周;GSC 数据晚 3 天)

| 周 | 天数 | 曝光 | 日均曝光 | 点击 |
|---|---|---|---|---|
| 2026-09-21 | 7 | 0 | 0.0 | 0 |
| 2026-09-28 | 7 | 31 | 4.4 | 0 |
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
| 2026-12-14 | 6 | 33 | 5.5 | 0 |

## Google 重点页面的搜索表现

本期 2026-12-13 至 2026-12-19，上期从 2026-12-06 开始。两期各 7 天。零表示未返回曝光或点击记录，新上线的页面可能尚未覆盖完整周期。

| 页面 | 上期曝光 | 本期曝光 | 上期点击 | 本期点击 |
|---|---:|---:|---:|---:|
| /p/guide/boi-faq.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/guide/boi-faq.html | 0 | 0 | 0 | 0 |
| /p/guide/royal-gazette.html | 0 | 8 | 0 | 0 |
| /zh-hant/p/guide/royal-gazette.html | 0 | 0 | 0 | 0 |
| /p/guide/boi-local-content.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/guide/boi-local-content.html | 0 | 0 | 0 | 0 |
| /p/t/land-use.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/t/land-use.html | 0 | 0 | 0 | 0 |
| /p/t/boi.html | 0 | 1 | 0 | 0 |
| /zh-hant/p/t/boi.html | 0 | 0 | 0 | 0 |
| /p/t/income-tax.html | 0 | 0 | 0 | 0 |
| /zh-hant/p/t/income-tax.html | 0 | 0 | 0 | 0 |

## 未带外部来源域名的浏览

按访客当天的行为归类。当天另有来源或推广标记 35 次，有互动 180 次，短时密集浏览 0 次，其他多次浏览 184 次，仅一次 594 次。
短时密集指当天全部浏览集中在 10 秒内，至少 5 个不同路径，未记录来源或互动。仅供排查，仍计入总数。

## Google 主要入口（28 天，按点击排序）

| 页面 | 曝光 | 点击 | 平均排名 |
|---|---|---|---|
| /p/th-gaz-20260401-40-2569-ii-2-19.html | 5 | 1 | 2.6 |
| /zh-hant/p/th-gaz-20260324-2-2569.html | 1 | 1 | 1 |
| / | 6 | 0 | 4.5 |
| /about.html | 2 | 0 | 7.5 |
| /p/guide/royal-gazette.html | 13 | 0 | 9.4 |
| /p/index.html | 47 | 0 | 9.5 |
| /p/t/boi.html | 1 | 0 | 1 |
| /p/t/ev-auto.html | 3 | 0 | 3 |
| /p/t/income-tax.html | 2 | 0 | 8.5 |
| /p/t/industrial-standards.html | 2 | 0 | 1 |
| /p/t/land-property.html | 2 | 0 | 1 |
| /p/th-boi-20250130-136475.html | 2 | 0 | 5.5 |
| /p/th-boi-20250218-136588.html | 1 | 0 | 3 |
| /p/th-boi-20250317-136728.html | 1 | 0 | 5 |
| /p/th-boi-20250605-137006.html | 1 | 0 | 3 |

## Google 搜索词(28 天)

| 搜索词 | 曝光 | 点击 | 排名 |
|---|---|---|---|
| apex green industrial estate | 1 | 0 | 3 |
| gazette แปล | 1 | 0 | 71 |
| pdf | 1 | 0 | 2 |
| ขอไฟล์pdf | 1 | 0 | 6 |
| ไฟล์pdf | 1 | 0 | 4 |
| タイ boi 条件違反 | 1 | 0 | 18 |
| 普吉島 | 1 | 0 | 6 |
| 泰国皇家公报 | 1 | 0 | 6 |
| 泰國供應鏈在地化 政策 | 3 | 0 | 80 |
| 泰國變更土地用途 申請 | 1 | 0 | 3 |
| 泰國變更土地用途 申請程序 | 7 | 0 | 38.6 |
| 開戶問題 | 1 | 0 | 1 |

## Google 收录状态分布(已检查的简体页)

- 已提交，且已编入索引:858
- Google 无法识别此网址:109
- 已发现 - 尚未编入索引:56
- 被“noindex”标记排除了:18
- 已抓取 - 尚未编入索引:7

## Google 收录状态分布(已检查的繁体页,单列)

- 已提交並建立索引:28
- 已找到 - 目前尚未建立索引:6
- Google 無法辨識的網址:3

## Bing 搜索词

- 12 月 17 日消息，泰国海关厅披露，泰国内阁已于 12 月 16 日批准财政部提案，对废钢铁、废铜、废铝废料征收 50% 出口关税，为法定最高税率，临时实施一年，正式生效时间以《皇家公报》公告为准，不锈钢废料及其他金属废料不在征税范围。:曝光 15 · 点击 1
- 泰国皇家公报:曝光 14 · 点击 2
- 泰国皇家政府公报:曝光 8 · 点击 1
- 清迈倡议:曝光 5 · 点击 0
- 泰国皇家公报网站:曝光 4 · 点击 0
- 清迈协议:曝光 4 · 点击 0
- 泰国政府公报网:曝光 4 · 点击 1
- 泰国政府公报百度百科:曝光 4 · 点击 0
- 泰国央行:曝光 4 · 点击 0
- 泰国政府公报网站:曝光 4 · 点击 0

## 爬虫抓取(近 7 天)

| 爬虫 | 类型 | 次数 | 取到页面 | 不同地址数 | 最近 |
|---|---|---|---|---|---|
| Bingbot | 搜索 | 1616 | 1581 | 1110 | 2026-12-22 |
| Amazonbot | AI | 1508 | 514 | 1508 | 2026-12-22 |
| Sogou | 搜索 | 1060 | 97 | 107 | 2026-12-21 |
| Baiduspider | 搜索 | 699 | 143 | 163 | 2026-12-22 |
| Googlebot | 搜索 | 507 | 272 | 244 | 2026-12-22 |
| OAI-SearchBot | AI | 451 | 296 | 307 | 2026-12-22 |
| Applebot | 搜索 | 318 | 35 | 57 | 2026-12-21 |
| PetalBot | 搜索 | 317 | 317 | 310 | 2026-12-19 |
| YandexBot | 搜索 | 262 | 165 | 165 | 2026-12-22 |
| GPTBot | AI | 185 | 160 | 180 | 2026-12-21 |
| PerplexityBot | AI | 162 | 160 | 157 | 2026-12-20 |
| ChatGPT-User | AI | 66 | 66 | 45 | 2026-12-21 |
| Meta-AI | AI | 39 | 39 | 39 | 2026-12-21 |
| Bytespider | AI | 22 | 2 | 12 | 2026-12-17 |
| DuckDuckBot | 搜索 | 8 | 3 | 6 | 2026-12-21 |
| DuckAssistBot | AI | 6 | 3 | 4 | 2026-12-20 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-12-22 |
| Claude-User | AI | 1 | 1 | 1 | 2026-12-21 |

## AI 页面读取（近 7 天）

按 User-Agent 推断用途，只计返回 200 的网页请求。抓取记录无法证明曝光或引用。

| 用途 | 读取次数 | 不同地址 |
|---|---|---|
| AI 搜索 | 459 | 402 |
| 用户请求读取 | 67 | 46 |
| 其他 AI | 715 | 646 |

AI 搜索读取较多的页面

- /p/t/boi.html（6 次）
- /p/who/foreign_company.html（6 次）
- /p/who/foreign_investor.html（6 次）
- /（4 次）
- /p/th-cabx-20261215-d0e871ead4.html（3 次）
- /p/t/ev-auto.html（2 次）
- /p/t/excise.html（2 次）
- /p/t/social-security.html（2 次）
- /p/th-boi-20261214-139798.html（2 次）
- /p/th-boi-20261214-139799.html（2 次）

## 来访渠道(近 7 天)

- 搜索 · Bing:8
- 搜索 · 百度:4
- 搜索 · 搜狗:1

## GEO 实测(Perplexity)

本次没有取得有效回答，无法计算品牌提及率和引用率。
- ⚠️ 2027年在泰国建厂申请BOI，最低投资额是多少？土地和流动资金算吗？ —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:0 个 URL
- GSC sitemap:已存在
