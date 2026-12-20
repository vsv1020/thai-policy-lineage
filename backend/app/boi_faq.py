"""BOI 公告逐条核对后的问答。正文、引用、结构化数据和文本索引共用同一份内容。"""
from dataclasses import dataclass
from urllib.parse import urlsplit

from .config import settings

PATH = "p/guide/boi-faq.html"
EDITED = "2026-12-20"
HEADING = "泰国 BOI 投资问答与公告原文"
LEAD = ("从 2027 年首个工作日起递交泰国 BOI 申请，生产类项目一般至少投资 2,000 万泰铢，"
        "土地费和流动资金不计入。中小企业另有专项条件。下列问答按公告列出适用范围、例外和计算方法。")


@dataclass(frozen=True)
class Question:
    anchor: str
    uid: str
    clause: str
    question: str
    answer: str


QUESTIONS = (
    Question("minimum", "TH-BOI-20261214-139798", "11/2569 第 1、2 条",
             "2027 年申请泰国 BOI，建厂最低要投多少钱？",
             "泰国 BOI 第 11/2569 号公告规定，自 2027 年首个工作日起提交的申请，生产类每个项目至少投资 2,000 万泰铢，"
             "其他类一般至少 100 万泰铢，均不含土地费和流动资金。其他类有专项规定的按清单执行，知识密集型业务也要查类别清单。"
             "例如，生产项目预算 2,300 万泰铢，扣除土地费 300 万和流动资金 200 万后只剩 1,800 万，尚差 200 万。"
             "项目须在使用企业所得税免税优惠前完成规定的最低投资。"),
    Question("sme", "TH-BOI-20261214-139800", "13/2569 第 2 至 4 条、第 6 条",
             "外资控股公司能用泰国 BOI 中小企业的 50 万泰铢门槛吗？",
             "外资持股超过一半的公司不符合泰国 BOI 第 13/2569 号公告的持股条件。该措施要求泰籍自然人持有至少 51% 的注册资本，"
             "且有签字权的董事中超过一半须为泰籍自然人。自 2027 年首个工作日起申请，符合条件的项目最低投资额为 50 万泰铢，"
             "不含土地费和流动资金。还须核对行业清单、营收、负债和机器设备等条件，并在申请前完成 SME ONE ID 登记。"),
    Question("investment", "TH-BOI-20261214-139799", "12/2569 第 2.1 至 2.5 条、第 4 条",
             "泰国 BOI 投资刺激措施的 40% 和 20 亿泰铢怎么算？",
             "泰国 BOI 第 12/2569 号公告要求，促进证书签发后 12 个月内，实际投资须同时达到获批投资额的 40% 和 20 亿泰铢，"
             "不含土地费和流动资金。例如，获批投资额为 60 亿泰铢，实际投资至少要达到 24 亿。证明原则上须在发证后 18 个月内提交，"
             "延期须获准。申请窗口为 2027 年首个至最后一个工作日，仅适用符合条件的 A1 至 A4 类项目，数据中心和发电业务等除外。"),
    Question("furniture", "TH-BOI-20261214-139801", "ง.2/2569 第 1、2 条",
             "2027 年在泰国新建家具厂，还能申请 BOI 优惠吗？",
             "泰国 BOI 第 ง.2/2569 号公告规定，自 2027 年首个工作日起提交的申请，家具或零部件生产（9.12）等五类新项目停止按原清单给予投资促进。"
             "另外四类为 9.8、9.10、9.11 和 9.14。符合条件的企业仍可按中小企业投资促进措施提出申请，须另查该措施的行业及股权要求。"),
    Question("land", "TH-BOI-20261214-139803", "ส.6/2569 第 1、2 条",
             "项目拿到 BOI 促进证书就能在泰国持有土地吗？",
             "仅凭 BOI 促进证书无法确认土地所有权资格。泰国 BOI 第 ส.6/2569 号公告针对第 ส.7/2568 号公告所列业务，"
             "明确不允许其持有土地所有权，也不批准通过修改项目追加《投资促进法》第 27 条权益。"
             "范围包括正在审理的项目修改和土地所有权申请，以及自 2026 年 11 月 28 日起提交的此类申请。应先核对项目业务类别。"),
    Question("data-center", "TH-BOI-20260715-139067", "ส.3/2569 第 2 至 4 条",
             "泰国数据中心申请 BOI 前，要先取得谁的批准？",
             "按泰国 BOI 第 ส.3/2569 号公告，8.2.1.1 类和 8.2.1.2 类数据中心在提交投资促进申请前，须取得 BOI 授权小组委员会的同意。"
             "规定适用于自 2026 年 7 月 15 日起提交的申请，也覆盖按旧政策申报且仍在审理的项目，以及导致 IT 负载增加超过 30% 的项目修改申请。"),
    Question("mit", "TH-BOI-20250722-137196", "6/2568 第 3.2 至 3.4 条",
             "泰国智能电子产品项目怎样计算本地零部件比例，何时交 MiT 证明？",
             "按泰国 BOI 第 6/2568 号公告，智能电子产品项目以泰国国内零部件价值除以原材料总值，比例须至少达到 40%。"
             "申请该项优惠的期限为 2026 年最后一个工作日。泰国工业联合会出具的 Made in Thailand（MiT）证明须在原企业所得税免税期结束前提交，"
             "同时不得晚于 2027 年最后一个工作日。若原免税期先结束，须在该免税期结束前交证。"),
)


def sources(entries: list[dict]) -> dict[str, dict]:
    """完整来源才发布，避免缺失原文时继续展示脱离依据的答案。"""
    by_uid = {x["uid"]: x for x in entries}
    docs = {}
    for q in QUESTIONS:
        doc = by_uid.get(q.uid)
        if not doc or not doc.get("points") or not doc.get("date"):
            return {}
        url = urlsplit(doc.get("official") or "")
        if url.scheme != "https" or url.hostname != "www.boi.go.th" or not url.path.endswith(".pdf"):
            return {}
        docs[q.uid] = doc
    return docs


def markdown(docs: dict[str, dict]) -> list[str]:
    url = f"{settings.site_url}/{PATH}"
    lines = [f"## [{HEADING}]({url})", "", f"整理于 {EDITED}，适用条件以泰文公告及后续修订为准。", ""]
    for q in QUESTIONS:
        doc = docs[q.uid]
        lines += [f"- [{q.question}]({url}#{q.anchor}) {q.answer} "
                  f"[BOI {q.clause}，{doc['date']}]({doc['official']})"]
    return lines + [""]


def render(docs: dict[str, dict]) -> str:
    from .seo import SITE_NAME, _base, _crumbs_ld, _foot, _head, _lang, _root, e, slug
    url = f"{_base()}/{PATH}"
    org = {"@type": "Organization", "@id": f"{settings.site_url}/#org",
           "name": SITE_NAME, "url": settings.site_url + "/"}
    questions, sections = [], []
    for q in QUESTIONS:
        doc = docs[q.uid]
        link = f"{url}#{q.anchor}"
        src = doc["official"]
        questions.append({"@type": "Question", "@id": link, "url": link, "name": q.question,
                          "acceptedAnswer": {"@type": "Answer", "text": q.answer, "inLanguage": _lang(),
                                             "citation": src, "author": org}})
        sections.append(f'''<section id="{q.anchor}" class="boi-answer">
<h2>{e(q.question)}</h2>
<p>{e(q.answer)}</p>
<p class="scope-note"><a class="original" href="{e(src)}" target="_blank" rel="noopener">BOI {e(q.clause)}（泰文 PDF）↗</a>
 · <time datetime="{doc['date']}">{doc['date']}</time> · <a href="../{slug(q.uid)}.html">公告摘要</a></p>
<p class="answer-tools"><a href="#{q.anchor}">本题链接</a>
<button type="button" hidden>复制引用</button><span role="status"></span></p></section>''')
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "url": url, "name": HEADING,
           "description": LEAD, "inLanguage": _lang(), "author": org, "publisher": org,
           "dateModified": EDITED, "mainEntity": questions},
          _crumbs_ld([(HEADING, url)])]
    toc = "".join(f'<li><a href="#{q.anchor}">{e(q.question)}</a></li>' for q in QUESTIONS)
    body = f'''
<nav class="crumb"><a href="../../index.html">首页</a> / <a href="../index.html">全部政策</a> / BOI 问答</nav>
<article class="examples boi-guide boi-faq">
<h1 class="d-title">{HEADING}</h1>
<p class="lede">{LEAD}</p>
<p class="scope-note">{SITE_NAME} · <time datetime="{EDITED}">{EDITED}</time> 整理 · <a href="../../about.html#source">来源与翻译说明</a>。
办理前请核实后续修订及项目批复，中文仅供参考。</p>
<nav aria-label="问题目录"><ol>{toc}</ol></nav>
{"".join(sections)}
<p><a href="../t/boi.html">查看 BOI 公告汇总</a> · <a href="boi-local-content.html">对照各行业的本地零部件比例</a></p>
</article>
<script src="{_root('../../')}js/boi-faq.js" defer></script>'''
    return _head(HEADING + " | " + SITE_NAME, LEAD, url, ld, up="../../") + body + _foot("../../")
