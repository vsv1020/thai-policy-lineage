# 政策脉络 · 泰国 — Thai Policy Lineage

> 面向在泰生活、经商和投资的中文读者，提供泰国官方文件的中文摘要、检索和原文链接。
> Thai policy search and source verification for Chinese-speaking readers.

[政策脉络 · 泰国](https://www.thaipolicy.com/) · [繁體中文](https://www.thaipolicy.com/zh-hant/)

首页按内阁决议、皇家公报、BOI 和税务厅分别列出收录数量与最新文件日期。中文摘要由 AI 整理，核对文号、适用条件和生效日期时请查泰文原文。

## 仓库结构

```
index.html            首页模板与导出的静态正文
css/ js/              前端:api.js 取数与降级 · data.js 订阅与脉络 · search.js 检索 · dims.js 七维 · app.js 图表
backend/              Python 后端:FastAPI + SQLAlchemy + 每日采集定时器(见 backend/README.md)
data/vocab.json       受控词表:领域/机关/法律形式/工具/目标/环节/关系/作用对象
data/policies/        事实层(JSONL,可 review 的政策记录)
data/site/            派生层(backend/app/export.py 导出,禁止手改)
tools/validate.py     纯标准库校验器(词表、关系、日期顺序、编辑红线)
pipeline/             早期抓取 PoC(已由 backend/app/collect.py 接管)
.github/workflows/collect.yml  每日自动采集 → 翻译 → 导出 → 提交
p/                    每条政策的静态落地页,以及领域页、专题页、周汇总、皇家公报指南(SEO,由 export 生成)
zh-hant/              以上静态页的繁体中文版(OpenCC s2tw 转换 + config/hant.json 覆盖表,由 export 生成)
config/ads.json       广告位配置(默认关闭,类别白名单)
config/analytics.json 站点统计配置(自建 /admin 后台 + 可选 Cloudflare/Plausible)
admin.html            站点统计后台(需 ADMIN_TOKEN)
docs/deploy.md · docs/monetization.md · docs/analytics.md · docs/seo.md   上线手册 · 营收与广告位 · 站点统计 · SEO/GEO 与每日监控
deploy/install.sh     一键部署到 Linux 服务器(Docker + Postgres + 宿主机 nginx/certbot HTTPS + 定时同步与备份)
docs/research-report.md   完整调研报告
```

## 架构

```
data/vocab.json ─┐
data/policies/*.jsonl ─┴→ app.ingest ──→ 数据库 ──→ app.api  ──→ 前端(首选)
                                          │           SQLite 开发 / Postgres 生产
每日采集 app.collect ──→ 追加 JSONL ───────┤
(data.go.th 官方接口)  └→ 写库             └→ app.export → data/site/*.json(静态降级)
```

**数据库是运行时存储,git 里的 JSONL 是可 review 的事实记录**,采集两边都写。
对一个卖「可溯源」的产品,审计轨迹本身就是功能。字段含义与设计理由见
[data/README.md](data/README.md),部署见 [backend/README.md](backend/README.md)。

首页正文、目录和单份文件可直接阅读。互动功能优先访问 API，失败时读取 `data/site/*.json`。检索时通过 `POST /api/search` 获取匹配总数和前 300 条列表信息，打开详情才读取单份文件。静态站或接口故障时浏览器读取一次政策快照并在本地检索。打开趋势或形态页才加载图表库。

```bash
cd backend && pip install -r requirements.txt
python3 -m app.ingest --reset   # 建表 + 载入词表与事实层
uvicorn app.main:app --port 8000  # 同时提供 API(/docs)与静态站(/)
```

## 关键性质

- **所有分析都是算出来的**:风向指数、生效日历、首页选条、趋势聚合、政策维度七维,
  全部由 `backend/app/analytics.py` 从数据库聚合。结构上排除了「为了让页面有变化而编造数字」。
- **每个维度自报样本量**:不足阈值就显示「数据不足:仅 N 条样本」而不是画一张看起来
  很确定的图。图表只反映已收录、已完成相应标注的样本。
- **导出是纯函数**(「现在」取上次采集时间而非运行时刻),所以 CI 能用
  `git diff --quiet -- data/site/` 抓出手改派生文件或漏跑导出。
- **区分决议、刊登、生效、意见截止日**。内阁数据的 `pending_gazette` 用于内部匹配，公开页面仅确认已作出决议。是否涉及法规、生效日期都须另查原文。
- **词表是真表 + 外键**:未知领域/机关/工具 id 由数据库拒绝,不依赖应用层记得校验。

## 界面

- **最新收录**展示来源、日期、标题、正文要点和原文入口。
- **检索**支持中泰文关键词、机关和文号，可按领域、影响对象、法律形式筛选。
- **政策详情**:中文摘要 · 关键字段卡 · 生命周期时间线 · 原文对照 · 免责声明
- **同名系列与脉络**:同一议题的"旧规 → 转折 → 补丁 → 决议 → 听证 → 现行版 → 前瞻"完整链条(人工考证的议题);
  以及同一机关以同一泰文标题、在不同日期先后刊登的文件(如多次调整的利率公告、第 14–16 号延期公告),由官方标题自动归组,
  不推断后一份是否取代前一份;落地页之间也互相链接
- **形态分析**:政策形态画像 —— 法律层级 × 强制力 × 政策工具类型 × 生命周期状态,领域 × 法律形式矩阵,按季度的形态演变,各领域形态指纹;解读文字由数据生成
- **政策维度**:七维分析(工具结构演变 / 工具×目标空白 / 法律形式与强制力 / 作用对象 / 机构联署 / 一致性冲突检测 / 执行完整度)
- **趋势看板**:发文量时序 · 风向指数 · 部委活跃度热力 · 上升话题榜
- **管理后台** `/admin`(站长,需令牌):「采集状态」—— 数据源健康 · 每日运行记录 · 翻译队列 · 数据新鲜度;前台不显示
- **统计后台** `/admin`(站长):浏览/访客 · 热门政策 · 来源与 UTM · 站内检索词与零结果检索 ·
  外链(官方原文)点击 · 广告 CTR · 打赏漏斗 · 设备/语言/时段。无 Cookie、不存 IP,见 [docs/analytics.md](docs/analytics.md)

## 数据管线(PoC)

```bash
cd pipeline && pip install -r requirements.txt
python fetch_gazette.py --limit 3   # 皇家公报月度索引 → data/processed/gazette_index.csv
python fetch_cabinet.py --limit 2   # 内阁决议年度数据 → data/processed/cabinet_index.csv
```

数据走 data.go.th 官方开放接口(DGA Open Government License 明确允许复制、传播、再利用),内置礼貌限速;详见 [pipeline/README.md](pipeline/README.md)。

## 自动化采集与呈现

```
GitHub Actions(每天曼谷 07:23)
  └─ app.collect   data.go.th 官方接口(公报、内阁决议)+ 税务厅「新法」RSS + BOI 公告列表
                   → 佛历换算 → 红线过滤 → 跨来源去重 → 追加 JSONL
  └─ app.enrich    DeepSeek(或 Claude)把泰文标题翻译分类成中文结构化记录(受词表约束)
  └─ app.export    → data/site/*.json + p/*.html 落地页(及 zh-hant/ 繁体版)+ sitemap.xml
  └─ git commit    → GitHub Pages 自动呈现
```

- **失败会响**:所有数据源失败时工作流变红,GitHub 给仓库所有者发邮件;失败事实本身也提交进仓库,
  后台「采集状态」显示「管道中断」。取代了原先每天开一个 LLM 会话的方案 —— 那个方案六周零提交却一直显示成功。
- **只呈现可呈现的**:待翻译(无中文标题)与判定无关(人事任免、授勋)的条目只留在 JSONL 审计记录里,
  不会以空标题出现在首页。
- **三条编辑红线机械执行**:王室相关标题连模型都不发;模型只能从词表枚举里选 id,返回后再校验一次;
  没有日期不入库,没有官方链接不编。全部有测试覆盖。
- 翻译模型:配了 `DEEPSEEK_API_KEY` 用 DeepSeek,否则用 Claude(`ANTHROPIC_API_KEY`);都没配时翻译步骤自动跳过,采集照常。

上线步骤见 [docs/deploy.md](docs/deploy.md),营收与广告位见 [docs/monetization.md](docs/monetization.md),SEO/GEO 与每天 03:00 的收录监控见 [docs/seo.md](docs/seo.md)。

**注意**:泰国政府站点可能拦截海外 IP。GitHub Actions 跑在美国;第一次运行若数据源 403,
在仓库 Secrets 里配 `THAI_EGRESS_PROXY`(泰国出口代理)后重跑。只有 `THAI_EGRESS_HOSTS`
(默认 `data.go.th,soc.go.th,gdcatalog.go.th`)走代理,税务厅、BOI 官网直连。

**数据来源与更新节奏**

| 来源 | 内容 | 说明 |
|---|---|---|
| data.go.th `dataset_02_04` | 皇家公报月度索引 | 内阁秘书处维护;2026-04 之后未再更新 |
| data.go.th `dataset_02_03` | 内阁决议年度数据 | 附决议确认函 PDF(扫描件,OCR 读正文);同上 |
| rd.go.th `rss.xml` | 税务厅「新法」(皇家法令、财政部公告、税务厅公告) | 只收链接到新法 PDF 的条目;日期为官网发布日 |
| boi.go.th 公告列表 | BOI / 投资促进委员会公告、办公室公告、说明 | 列表页内嵌 JSON;按「ยกเลิก…ที่ X」建立替代关系 |

部门官网发布的文件之后若也出现在公报数据里,按泰文标题(且日期相差 90 天内)认作同一份,只补原文链接、不重复入库。
公报官网 ratchakitcha.soc.go.th 与 resolution.soc.go.th 的网页有人机验证,不抓取。

## 设计原则(合规红线,见调研报告第七章)

1. 只处理官方文本 —— 泰国《版权法》B.E. 2537 第 7 条:法律、公告、判决及官方报告不受版权保护;
2. 王室相关内容零加工、零评论;
3. 名单类公告不建人名索引(PDPA);
4. 每条内容附泰文原文链接。公报有卷期时列出编号，非官方翻译以原文为准。
5. **没有官方原文就不上前台** —— 必须有泰国政府域名(`*.go.th`)的原文链接,律所、媒体等二手引述不算;缺原文的条目只留在事实层,管理后台「采集状态」列出清单,补上链接后自动上线。议题脉络、冲突检测、周期性截止日同样只引用已考证的内容。

## License

代码使用 MIT 许可。官方文件以各原始发布机构的版本为准。
