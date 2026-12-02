# SEO / GEO 日报 · 2026-12-03

站点 https://www.thaipolicy.com · 生成于 2026-12-03T03:14:47+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 4 个,建议 2 个。
- Google 收录(简体):已检查 678 页,确认收录 611 页(sitemap 里简体 678 页)。
- 近 7 天抓取:Googlebot 959 · Bingbot 7051 · 百度 0 · AI 爬虫 532(其中成功取到页面 390 次);来访:搜索 1 · AI 3。

## 待处理问题

- **🟠 需处理** `crawl_errors` 爬虫近两天遇到 3 个报错路径
  - 建议:404 通常是删掉的旧页面(可在 nginx 加 301)或错误链接;5xx 查服务器日志
  - 404 /zh-hant/p/th-cabx-20261124-2569.html(Bingbot,最近 2026-12-02)
  - 404 /zh-hant/p/th-boi-20260311-138643.html(Bingbot,最近 2026-12-02)
  - 404 /zh-hant/p/th-gaz-20260325-2569-109585.html(Bingbot,最近 2026-12-02)
- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🟠 需处理** `gsc_visibility_drop` Google 每日曝光近 7 天的中位数 4,比之前 3 周的中位数 11 低 64%(自 2026-11-24 起)
  - 建议:先对照这段时间有没有大批新增页面、改版或下线:大批程序化页面同时放出可能招致 Google 整站降权,可暂停新页面进 sitemap、给低价值页面加 noindex;在 Search Console 效果报告里按页面、搜索词对比前后两段找掉的部分
- **🟠 需处理** `page:hreflang 不全` 40 个页面:hreflang 不全
  - 建议:落地页模板在 backend/app/seo.py 的 render_page / _head
  - https://www.thaipolicy.com/p/who/traveller.html
  - https://www.thaipolicy.com/p/who/thai_employer.html
  - https://www.thaipolicy.com/p/who/local_government.html
  - https://www.thaipolicy.com/p/who/importer.html
  - https://www.thaipolicy.com/p/who/foreign_resident.html
  - https://www.thaipolicy.com/p/who/foreign_investor.html
  - https://www.thaipolicy.com/p/who/foreign_company.html
  - https://www.thaipolicy.com/p/who/consumer.html
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `gsc_not_indexed` 已检查 678 个简体页,67 页未被 Google 收录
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
  - /p/th-boi-20241024-136366.html
  - /p/th-boi-20241118-136216.html
  - /p/th-boi-20241125-136239.html
  - /p/th-boi-20241220-136328.html
  - /p/th-boi-20250117-136468.html
  - /p/th-boi-20250131-136524.html
  - /p/th-boi-20250204-136531.html
  - ……共 20 项,完整列表见 latest.json

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 678 (-4930) |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 40 (+40) |
| 内容单薄页数(抽查) | 0  |
| Google 已确认收录(简体) | 611 (-288) |
| Google 已检查(简体) | 678 (-711) |
| Google 已确认收录(繁体) | 0 (-126) |
| Google 已检查(繁体) | 0 (-239) |
| Google 曝光(28 天) | 508 (-6) |
| Google 点击(28 天) | 9 (-1) |
| Google 日均曝光(近 7 天) | 23.0 (-14.3) |
| Google 日均曝光(之前 21 天) | 16.5 (+4.5) |
| Google 平均排名 | 7.6  |
| Bing 已收录 | 3946  |
| Bing 曝光 | 251  |
| Googlebot 抓取(7 天) | 959 (-109) |
| Bingbot 抓取(7 天) | 7051 (-848) |
| 百度蜘蛛抓取(7 天) | 0 (-63) |
| AI 爬虫抓取(7 天) | 532 (+70) |
| 搜索爬虫成功取到页面(7 天) | 13853 (-2052) |
| AI 爬虫成功取到页面(7 天) | 390 (+75) |
| 简体落地页被搜索爬虫抓取占比 % | 45.7 (-37.5) |
| 繁体落地页数(sitemap) | 0 (-2658) |
| 繁体落地页被搜索爬虫抓取数 | 0 (-2656) |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 1 (-2) |
| AI 来源访问(7 天) | 3 (-2) |
| AI 实测引用本站(题) | 0  |
| 今日 IndexNow 提交 | 4  |

## Google 每周曝光(近 90 天,按周一开始的自然周;GSC 数据晚 3 天)

| 周 | 天数 | 曝光 | 日均曝光 | 点击 |
|---|---|---|---|---|
| 2026-08-31 | 5 | 0 | 0.0 | 0 |
| 2026-09-07 | 7 | 0 | 0.0 | 0 |
| 2026-09-14 | 7 | 0 | 0.0 | 0 |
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
| 2026-11-30 | 1 | 6 | 6.0 | 0 |

## Google 搜索词(28 天)

| 搜索词 | 曝光 | 点击 | 排名 |
|---|---|---|---|
| apex green industrial estate | 1 | 0 | 3 |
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

- 已提交，且已编入索引:611
- 已发现 - 尚未编入索引:51
- Google 无法识别此网址:16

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
| Bingbot | 搜索 | 7051 | 6997 | 2262 | 2026-12-03 |
| Applebot | 搜索 | 6278 | 4471 | 4489 | 2026-12-03 |
| PetalBot | 搜索 | 1691 | 1678 | 1524 | 2026-12-03 |
| Googlebot | 搜索 | 959 | 648 | 472 | 2026-12-03 |
| OAI-SearchBot | AI | 329 | 272 | 279 | 2026-12-03 |
| Sogou | 搜索 | 179 | 28 | 41 | 2026-12-02 |
| Meta-AI | AI | 70 | 7 | 21 | 2026-12-01 |
| GPTBot | AI | 64 | 48 | 59 | 2026-12-02 |
| ChatGPT-User | AI | 60 | 60 | 53 | 2026-12-03 |
| YandexBot | 搜索 | 36 | 29 | 31 | 2026-12-02 |
| PerplexityBot | AI | 5 | 2 | 4 | 2026-11-28 |
| Bytespider | AI | 3 | 0 | 1 | 2026-11-30 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-11-28 |
| Claude-User | AI | 1 | 1 | 1 | 2026-12-02 |

## 来访渠道(近 7 天)

- 搜索 · Bing:1
- AI · ChatGPT:3

## GEO 实测(Perplexity)

- ⚠️ 泰国免签停留期最近有什么调整?内阁决议和公报是否一致? —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:4 个 URL
- GSC sitemap:已存在
