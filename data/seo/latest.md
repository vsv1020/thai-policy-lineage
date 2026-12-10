# SEO / GEO 日报 · 2026-12-11

站点 https://www.thaipolicy.com · 生成于 2026-12-11T03:14:21+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 3 个,建议 3 个。
- Google 收录(简体):已检查 678 页,确认收录 632 页(sitemap 里简体 678 页)。
- 近 7 天抓取:Googlebot 1136 · Bingbot 3256 · 百度 947 · AI 爬虫 2542(其中成功取到页面 2415 次);来访:搜索 6 · AI 0。

## 待处理问题

- **🟠 需处理** `crawl_errors` 爬虫近两天遇到 1 个报错路径
  - 建议:404 通常是删掉的旧页面(可在 nginx 加 301)或错误链接;5xx 查服务器日志
  - 404 /zh-hant/p/th-gaz-20260216-2569-105287.html(Bingbot,最近 2026-12-10)
- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🟠 需处理** `gsc_visibility_drop` Google 每日曝光近 7 天的中位数 5,比之前 3 周的中位数 10 低 50%(自 2026-12-02 起)
  - 建议:先对照这段时间有没有大批新增页面、改版或下线:大批程序化页面同时放出可能招致 Google 整站降权,可暂停新页面进 sitemap、给低价值页面加 noindex;在 Search Console 效果报告里按页面、搜索词对比前后两段找掉的部分
- **🔵 建议** `gsc_not_indexed` 已检查 678 个简体页,46 页未被 Google 收录
  - 建议:「已发现-尚未编入索引」多为权重/内链不足:加内链、丰富内容;「已抓取-尚未编入索引」多为内容单薄或重复
  - https://www.thaipolicy.com/p/guide/royal-gazette.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/energy.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/environment.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/ev-auto.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/excise.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/income-tax.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/industrial-standards.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/t/land-use.html(Google 无法识别此网址)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `never_crawled` 20+ 个落地页近 7 天未被搜索爬虫抓取
  - 建议:增加站内链接(首页、专题页、同领域推荐);新页面已通过 IndexNow 与 GSC sitemap 提交
  - /p/th-boi-20241024-136366.html
  - /p/th-boi-20241025-136110.html
  - /p/th-boi-20241101-136141.html
  - /p/th-boi-20241101-136142.html
  - /p/th-boi-20241104-136149.html
  - /p/th-boi-20241125-136238.html
  - /p/th-boi-20241125-136239.html
  - /p/th-boi-20241209-136276.html
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `thin_content` 抽查的 40 页中有 5 页摘要只依据标题(内容单薄)
  - 建议:单薄页面难以获得排名与 AI 引用:给 enrich 增加读取公报 PDF 正文的步骤,生成有实质内容的摘要与要点
  - https://www.thaipolicy.com/p/th-gaz-20260331-5ea2574d95.html
  - https://www.thaipolicy.com/p/th-gaz-20260331-fd611049fe.html
  - https://www.thaipolicy.com/p/th-gaz-20260401-36-2569.html
  - https://www.thaipolicy.com/p/th-gaz-20260411-0bed790b1b.html
  - https://www.thaipolicy.com/p/th-rd-20261029-mofdisaster18a.html

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 678  |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 5 (-24) |
| Google 已确认收录(简体) | 632 (+2) |
| Google 已检查(简体) | 678  |
| Google 已确认收录(繁体) | 0  |
| Google 已检查(繁体) | 0  |
| Google 曝光(28 天) | 491 (+13) |
| Google 点击(28 天) | 7  |
| Google 日均曝光(近 7 天) | 7.0 (+2.3) |
| Google 日均曝光(之前 21 天) | 21.0 (-0.2) |
| Google 平均排名 | 8.7 (+0.2) |
| Bing 已收录 | 3980 (-34) |
| Bing 曝光 | 295  |
| Googlebot 抓取(7 天) | 1136 (-45) |
| Bingbot 抓取(7 天) | 3256 (-172) |
| 百度蜘蛛抓取(7 天) | 947 (+43) |
| AI 爬虫抓取(7 天) | 2542 (-150) |
| 搜索爬虫成功取到页面(7 天) | 4491 (-123) |
| AI 爬虫成功取到页面(7 天) | 2415 (-170) |
| 简体落地页被搜索爬虫抓取占比 % | 29.3 (+1.9) |
| 繁体落地页数(sitemap) | 0  |
| 繁体落地页被搜索爬虫抓取数 | 0  |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 6 (+1) |
| AI 来源访问(7 天) | 0  |
| AI 实测引用本站(题) | 0  |
| 今日 IndexNow 提交 | 0  |

## Google 每周曝光(近 90 天,按周一开始的自然周;GSC 数据晚 3 天)

| 周 | 天数 | 曝光 | 日均曝光 | 点击 |
|---|---|---|---|---|
| 2026-09-07 | 4 | 0 | 0.0 | 0 |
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
| 2026-11-30 | 7 | 32 | 4.6 | 0 |
| 2026-12-07 | 2 | 26 | 13.0 | 0 |

## Google 搜索词(28 天)

| 搜索词 | 曝光 | 点击 | 排名 |
|---|---|---|---|
| apex green industrial estate | 1 | 0 | 3 |
| gazette แปล | 1 | 0 | 71 |
| pdf | 1 | 0 | 2 |
| royal thai government gazette | 1 | 0 | 10 |
| ขอไฟล์pdf | 1 | 0 | 6 |
| ไฟล์pdf | 1 | 0 | 4 |
| タイ boi 条件違反 | 1 | 0 | 18 |
| 普吉島 | 1 | 0 | 6 |
| 泰国皇家公报 | 1 | 0 | 6 |
| 泰國供應鏈在地化 政策 | 3 | 0 | 80 |
| 泰國變更土地用途 注意事項 | 1 | 0 | 65 |
| 泰國變更土地用途 申請 | 1 | 0 | 3 |
| 泰國變更土地用途 申請程序 | 10 | 0 | 34.3 |
| 泰國變更土地用途 限制 | 1 | 0 | 49 |
| 泰國電子產業 稅務優惠 | 4 | 0 | 63.8 |

## Google 收录状态分布(已检查的简体页)

- 已提交，且已编入索引:632
- 已发现 - 尚未编入索引:27
- Google 无法识别此网址:16
- 已抓取 - 尚未编入索引:3

## Bing 搜索词

- 泰国皇家公报:曝光 8 · 点击 1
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
| Bingbot | 搜索 | 3256 | 3221 | 1555 | 2026-12-11 |
| PerplexityBot | AI | 1918 | 1908 | 1831 | 2026-12-08 |
| Googlebot | 搜索 | 1136 | 652 | 329 | 2026-12-11 |
| Baiduspider | 搜索 | 947 | 199 | 224 | 2026-12-10 |
| Applebot | 搜索 | 444 | 48 | 71 | 2026-12-11 |
| ClaudeBot | AI | 303 | 282 | 286 | 2026-12-11 |
| Sogou | 搜索 | 218 | 30 | 41 | 2026-12-10 |
| PetalBot | 搜索 | 205 | 205 | 205 | 2026-12-10 |
| OAI-SearchBot | AI | 190 | 129 | 121 | 2026-12-11 |
| YandexBot | 搜索 | 172 | 134 | 134 | 2026-12-11 |
| Meta-AI | AI | 60 | 34 | 46 | 2026-12-08 |
| ChatGPT-User | AI | 42 | 42 | 35 | 2026-12-10 |
| GPTBot | AI | 26 | 20 | 21 | 2026-12-10 |
| Amazonbot | AI | 3 | 0 | 3 | 2026-12-10 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-12-07 |

## 来访渠道(近 7 天)

- 搜索 · Bing:6

## GEO 实测(Perplexity)

- ⚠️ 泰国免签停留期最近有什么调整?内阁决议和公报是否一致? —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:0 个 URL
- GSC sitemap:已存在
