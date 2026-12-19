"""分批放出:哪些页面现在可以被搜索引擎收录(index + 进 sitemap)。

2026-11-19…22 sitemap 从 679 个地址一次涨到 5512(补齐两年内阁决议、批量翻译、整套繁体版),
Google 先给了两三天的尖峰(每日曝光 106、119),随后跌到 1–4 次/天,比放出前的 10–15 还低 ——
时间上相邻,无法据此认定整站被降权。分批放出便于观察各批页面的实际表现。

状态在 data/policies/index_release.json(随采集一起提交,CI、GitHub 采集与服务器导出读同一份,结果一致):
- baseline:放量之前就在 sitemap 里的政策页与周汇总页(固定);
- released:{日期: [页面]},每天采集时由 advance() 追加;
- hant:是否全量开放对应的繁体页。关闭时仅允许 hant_paths 列出的路径,仍要求简体原页已放出。
- per_day:每天放出的页数;priority_domains:先放的领域(商业意图强的在前)。

简体版受控的只有政策页(p/th-….html)和周汇总页(p/week/YYYY-Www.html)，繁体版还要核对语言开放名单。
未放出的页面照常生成、可访问、站内链接不变,只是 noindex 且不进 sitemap。
文件不存在时(测试用的样例目录)一律可收录,行为与引入本机制之前相同。

    python -m app.release --advance [--date YYYY-MM-DD] [--force]   # 放出今天这一批
    python -m app.release --status                                  # 已放出 / 排队中各多少
"""
from __future__ import annotations

import argparse
import json
import logging
import re
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

from . import config
from .config import BKK, DATA_DIR, settings

log = logging.getLogger("policy.release")

FILE_NAME = "index_release.json"
HANT_DIR = "zh-hant"
_GATED = re.compile(r"^p/(?:th-[^/]+|week/\d{4}-W\d{2})\.html$")
# 日报里出现这个告警(Google 每日曝光比之前 3 周明显下降)时暂停放出:先稳住,再继续
PAUSE_ISSUE = "gsc_visibility_drop"
SEO_LATEST = DATA_DIR / "seo" / "latest.json"


def release_path() -> Path:
    return Path(config.POLICIES_DIR) / FILE_NAME


@dataclass(frozen=True)
class IndexPolicy:
    """allowed 为 None 表示不控制(全部可收录)。"""
    allowed: frozenset[str] | None = None
    hant: bool = True
    site: str = field(default_factory=lambda: settings.site_url)
    hant_paths: frozenset[str] = frozenset()

    def indexable(self, url: str) -> bool:
        if not url.startswith(self.site + "/"):
            return True
        rel = url[len(self.site) + 1:]
        if rel == HANT_DIR or rel.startswith(HANT_DIR + "/"):
            rel = rel[len(HANT_DIR) + 1:]
            if not self.hant and rel not in self.hant_paths:
                return False
        if self.allowed is None or not _GATED.match(rel):
            return True
        return rel in self.allowed


OPEN = IndexPolicy()


def _read(path: Path | None = None) -> dict | None:
    p = path or release_path()
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def load(path: Path | None = None) -> IndexPolicy:
    data = _read(path)
    if data is None:
        return OPEN
    allowed = set(data.get("baseline") or [])
    allowed.update(data.get("curated") or [])
    for pages in (data.get("released") or {}).values():
        allowed.update(pages)
    return IndexPolicy(frozenset(allowed), bool(data.get("hant", False)),
                       hant_paths=frozenset(data.get("hant_paths") or []))


@dataclass(frozen=True)
class Candidate:
    rel: str
    tier: int
    sort_date: str


def candidates(s, priority_domains: list[str]) -> list[Candidate]:
    """当前会生成的全部受控页面,带放出优先级:先按领域(priority_domains 的顺序,其余领域在后),
    同一档内新的在前;周汇总页排在所有政策页之后(成员先收录,汇总页才有意义)。"""
    from sqlalchemy import select

    from .models import Document
    from .seo import MIN_COLLECTION, slug, week_id

    rank = {d: i for i, d in enumerate(priority_domains)}
    other = len(priority_domains)
    out, weeks = [], {}
    for doc in s.scalars(select(Document)).all():
        dom = min(doc.domains, key=lambda x: x.seq).domain_id if doc.domains else ""
        d = doc.display_date.isoformat() if doc.display_date else ""
        out.append(Candidate(f"p/{slug(doc.uid)}.html", rank.get(dom, other), d))
        if d:
            weeks[week_id(d)] = weeks.get(week_id(d), 0) + 1
    out += [Candidate(f"p/week/{w}.html", other + 1, w) for w, n in weeks.items() if n >= MIN_COLLECTION]
    return out


def _paused(latest: Path = SEO_LATEST) -> str:
    try:
        issues = json.loads(latest.read_text(encoding="utf-8")).get("issues") or []
    except (OSError, ValueError):
        return ""
    hit = next((i for i in issues if i.get("code") == PAUSE_ISSUE), None)
    return hit["msg"] if hit else ""


def advance(s, today: date, path: Path | None = None, force: bool = False,
            latest: Path = SEO_LATEST) -> list[str]:
    """放出今天这一批(同一天重复调用不重复放)。返回本次放出的页面;没有状态文件时什么也不做。"""
    p = path or release_path()
    data = _read(p)
    if data is None:
        return []
    released = data.setdefault("released", {})
    key = today.isoformat()
    if key in released:
        return []
    why = "" if force else _paused(latest)
    if why:
        log.warning("暂停放出新页面:日报报告 Google 曝光下降(%s)", why)
        return []
    policy = load(p)
    pending = [c for c in candidates(s, data.get("priority_domains") or [])
               if c.rel not in (policy.allowed or ())]
    # 档位小的先放;同档内日期新的先放;最后按地址排,保证结果确定
    pending.sort(key=lambda c: (c.tier, _neg(c.sort_date), c.rel))
    batch = [c.rel for c in pending[: int(data.get("per_day", 40))]]
    if batch:
        released[key] = batch
        p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        log.info("放出 %d 页进入收录(排队中还剩 %d)", len(batch), len(pending) - len(batch))
    return batch


def _neg(d: str) -> str:
    """日期倒序用的排序键:把每一位数字取反,空日期排在最后。"""
    return "".join(chr(ord("9") - ord(ch) + ord("0")) if ch.isdigit() else ch for ch in d) if d else "~"


def status(s, path: Path | None = None) -> dict:
    data = _read(path)
    if data is None:
        return {"enabled": False}
    policy = load(path)
    cands = candidates(s, data.get("priority_domains") or [])
    live = {c.rel for c in cands}
    allowed = policy.allowed or frozenset()
    return {"enabled": True, "hant": policy.hant, "hant_paths": sorted(policy.hant_paths),
            "per_day": data.get("per_day"),
            "indexable": len(live & allowed), "queued": len(live - allowed),
            "days_left": -(-len(live - allowed) // max(int(data.get("per_day", 40)), 1)),
            "last_release": max(data.get("released") or {"—": 0})}


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")
    ap = argparse.ArgumentParser(description="分批放出页面进入搜索引擎收录")
    ap.add_argument("--advance", action="store_true", help="放出今天这一批")
    ap.add_argument("--date", help="按这一天放出(默认曼谷今天)")
    ap.add_argument("--force", action="store_true", help="日报报告曝光下降时也照常放出")
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args(argv)
    from .db import init_db, session_scope
    init_db()
    with session_scope() as s:
        if a.advance:
            day = date.fromisoformat(a.date) if a.date else datetime.now(BKK).date()
            print(json.dumps({"released": advance(s, day, force=a.force)}, ensure_ascii=False))
        print(json.dumps(status(s), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
