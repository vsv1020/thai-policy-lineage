# SEO / GEO 日报 · 2026-12-15

站点 https://www.thaipolicy.com · 生成于 2026-12-15T03:14:19+07:00(曼谷时间)。本文件由 `python -m app.seo_monitor` 生成,每日例行会话据此修改站点。

## 结论

- 严重问题 0 个,需处理 2 个,建议 2 个。
- Google 收录(简体):已检查 758 页,确认收录 695 页(sitemap 里简体 758 页)。
- Google 收录(繁体,单列):已检查 9 页,确认收录 9 页(sitemap 里繁体 9 页)。
- 近 7 天抓取:Googlebot 948 · Bingbot 2470 · 百度 557 · AI 爬虫 8139(其中成功取到页面 5793 次);来访:搜索 6 · AI 0。

## 待处理问题

- **🟠 需处理** `crawl_errors` 爬虫近两天遇到 29 个报错路径
  - 建议:404 通常是删掉的旧页面(可在 nginx 加 301)或错误链接;5xx 查服务器日志
  - 404 /p/th-boi-20241015-136054.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241220-136328.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241025-136110.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241101-136141.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241101-136142.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241104-136149.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241118-136216.html((Amazonbot,最近 2026-12-14)
  - 404 /p/th-boi-20241125-136238.html((Amazonbot,最近 2026-12-15)
  - ……共 20 项,完整列表见 latest.json
- **🟠 需处理** `geo_api` Perplexity 接口返回 401:You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.
  - 建议:账户额度用完(Key 本身有效,不用重新生成):到 console.perplexity.ai → Billing 充值或绑卡;充值后次日日报自动恢复,无需改 GitHub Secret
- **🔵 建议** `gsc_not_indexed` 已检查 758 个简体页,63 页未被 Google 收录
  - 建议:「已发现-尚未编入索引」多为权重/内链不足:加内链、丰富内容;「已抓取-尚未编入索引」多为内容单薄或重复
  - https://www.thaipolicy.com/p/t/environment.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/t/excise.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20260115-138447.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-boi-20260115-138449.html(已发现 - 尚未编入索引)
  - https://www.thaipolicy.com/p/th-boi-20260115-138450.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-cabx-20241224-2568-4d71ea22.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-cabx-20250113-long-term-resident-visa-ltr.html(Google 无法识别此网址)
  - https://www.thaipolicy.com/p/th-cabx-20250128-102bbf3a2d.html(Google 无法识别此网址)
  - ……共 20 项,完整列表见 latest.json
- **🔵 建议** `never_crawled` 20+ 个落地页近 7 天未被搜索爬虫抓取
  - 建议:增加站内链接(首页、专题页、同领域推荐);新页面已通过 IndexNow 与 GSC sitemap 提交
  - /p/th-boi-20241010-136030.html
  - /p/th-boi-20241024-136366.html
  - /p/th-boi-20241025-136110.html
  - /p/th-boi-20241101-136141.html
  - /p/th-boi-20241101-136142.html
  - /p/th-boi-20241104-136149.html
  - /p/th-boi-20241118-136216.html
  - /p/th-boi-20241125-136238.html
  - ……共 20 项,完整列表见 latest.json

## 关键指标(括号内为较前一日变化)

| 指标 | 今日 |
|---|---|
| sitemap 页面数 | 767 (+40) |
| 今日抽查页数 | 40  |
| 抽查有问题页数 | 0  |
| 内容单薄页数(抽查) | 0  |
| Google 已确认收录(简体) | 695 (+29) |
| Google 已检查(简体) | 758 (+40) |
| Google 已确认收录(繁体) | 9  |
| Google 已检查(繁体) | 9  |
| Google 曝光(28 天) | 479  |
| Google 点击(28 天) | 6  |
| Google 日均曝光(近 7 天) | 7.4  |
| Google 日均曝光(之前 21 天) | 20.3  |
| Google 平均排名 | 9.2  |
| Bing 已收录 | 3739 (-66) |
| Bing 曝光 | 338  |
| Googlebot 抓取(7 天) | 948 (+35) |
| Bingbot 抓取(7 天) | 2470 (-227) |
| 百度蜘蛛抓取(7 天) | 557 (-59) |
| AI 爬虫抓取(7 天) | 8139 (+4628) |
| 搜索爬虫成功取到页面(7 天) | 3765 (-180) |
| AI 爬虫成功取到页面(7 天) | 5793 (+2446) |
| 简体落地页被搜索爬虫抓取占比 % | 32.4 (+2.9) |
| 繁体落地页数(sitemap) | 2  |
| 繁体落地页被搜索爬虫抓取数 | 1 (-1) |
| 繁体成品可疑字形(处) | 0  |
| 搜索来源访问(7 天) | 6 (+2) |
| AI 来源访问(7 天) | 0  |
| 今日 IndexNow 提交 | 4 (-6) |

## Google 每周曝光(近 90 天,按周一开始的自然周;GSC 数据晚 3 天)

| 周 | 天数 | 曝光 | 日均曝光 | 点击 |
|---|---|---|---|---|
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
| 2026-12-07 | 6 | 50 | 8.3 | 0 |

## Google 主要入口（28 天，按点击排序）

| 页面 | 曝光 | 点击 | 平均排名 |
|---|---|---|---|
| /p/th-gaz-20260401-40-2569-ii-2-19.html | 5 | 1 | 2.6 |
| /zh-hant/p/t/gsb-savings.html | 1 | 1 | 1 |
| /zh-hant/p/th-gaz-20260324-2-2569.html | 1 | 1 | 1 |
| /zh-hant/p/th-gaz-20260407-2569-2569.html | 1 | 1 | 10 |
| /zh-hant/p/topic/biz.html | 3 | 1 | 7 |
| /zh-hant/p/topic/tax.html | 6 | 1 | 7 |
| / | 6 | 0 | 4.8 |
| /about.html | 3 | 0 | 7.3 |
| /p/guide/royal-gazette.html | 5 | 0 | 19 |
| /p/index.html | 46 | 0 | 9.5 |
| /p/t/ev-auto.html | 3 | 0 | 3 |
| /p/t/gsb-savings.html | 1 | 0 | 5 |
| /p/t/income-tax.html | 2 | 0 | 8.5 |
| /p/t/industrial-standards.html | 2 | 0 | 1 |
| /p/th-boi-20241209-136277.html | 1 | 0 | 1 |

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

- 已提交，且已编入索引:695
- 已发现 - 尚未编入索引:30
- Google 无法识别此网址:24
- 已抓取 - 尚未编入索引:5
- 被“noindex”标记排除了:4

## Google 收录状态分布(已检查的繁体页,单列)

- 已提交並建立索引:9

## Bing 搜索词

- 泰国皇家公报:曝光 10 · 点击 1
- 泰国皇家政府公报:曝光 8 · 点击 1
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
| Amazonbot | AI | 7428 | 5198 | 7426 | 2026-12-15 |
| Bingbot | 搜索 | 2470 | 2422 | 1601 | 2026-12-15 |
| Googlebot | 搜索 | 948 | 589 | 337 | 2026-12-15 |
| Applebot | 搜索 | 777 | 99 | 123 | 2026-12-15 |
| Baiduspider | 搜索 | 557 | 115 | 134 | 2026-12-14 |
| YandexBot | 搜索 | 438 | 319 | 317 | 2026-12-15 |
| Sogou | 搜索 | 410 | 44 | 57 | 2026-12-14 |
| ClaudeBot | AI | 332 | 284 | 288 | 2026-12-12 |
| PetalBot | 搜索 | 177 | 175 | 177 | 2026-12-15 |
| PerplexityBot | AI | 158 | 154 | 151 | 2026-12-14 |
| OAI-SearchBot | AI | 119 | 65 | 50 | 2026-12-15 |
| ChatGPT-User | AI | 46 | 45 | 43 | 2026-12-14 |
| Meta-AI | AI | 28 | 28 | 28 | 2026-12-12 |
| GPTBot | AI | 27 | 19 | 22 | 2026-12-14 |
| 360Spider | 搜索 | 2 | 2 | 1 | 2026-12-14 |
| Bytespider | AI | 1 | 0 | 1 | 2026-12-14 |

## 来访渠道(近 7 天)

- 搜索 · Bing:6

## GEO 实测(Perplexity)

本次没有取得有效回答，无法计算品牌提及率和引用率。
- ⚠️ 泰国免签停留期最近有什么调整?内阁决议和公报是否一致? —— HTTP 401 You exceeded your current quota, add credits at https://console.perplexity.ai/project/billing.

## 今日提交

- IndexNow:4 个 URL
- GSC sitemap:已存在
