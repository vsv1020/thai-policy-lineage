"""在已发布的快照上检索。索引按导出版本复用，查询不访问数据库。"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from threading import Lock
from typing import NamedTuple

from pydantic import BaseModel, Field

from .config import SITE_DIR

MAX_ROWS = 300
_index_lock = Lock()
_prefix = re.compile(r"\b(sor|por)\.?\s*(?=\d+/\d{4})", re.ASCII)


class SearchQuery(BaseModel):
    q: str = Field("", max_length=512)
    domain: str = Field("", max_length=128)
    party: str = Field("", max_length=128)
    form: str = Field("", max_length=128)


class Entry(NamedTuple):
    title: str
    text: str
    form: str
    parties: frozenset[str]
    row: dict


def _norm(text: str) -> str:
    return _prefix.sub(lambda m: "ส." if m[1] == "sor" else "ป.", text.lower())


@lru_cache(maxsize=1)
def _index(path: Path, inode: int, modified_ns: int, size: int):
    snapshot = json.loads(path.read_bytes())
    entries = []
    facets = {"domain": {}, "party": {}, "form": {}}
    for p in snapshot["policies"]:
        title = _norm((p["title_zh"] or "") + " " + (p["title_th"] or ""))
        rest = _norm(" ".join([p["summary_zh"] or "", " ".join(p["key_points"]),
                               p["doc_no"] or "", p["org"] or ""]))
        if p["domain"]:
            facets["domain"][p["domain"]] = p["domain_label"]
        if p["legal_form"]:
            facets["form"][p["legal_form"]] = p["legal_form"]
        for party in p["parties"]:
            facets["party"][party["id"]] = party["label"]
        row = {k: p[k] for k in ("uid", "date", "title_zh", "domain", "domain_label")}
        row["has_points"] = bool(p["key_points"])
        row["parties"] = [{"label": x["label"], "stance": x["stance"]} for x in p["parties"][:2]]
        entries.append(Entry(title, title + " " + rest, p["legal_form"],
                             frozenset(x["id"] for x in p["parties"]), row))
    return entries, facets, {k: snapshot["stats"][k] for k in ("total", "date_to")}


def find(query: SearchQuery) -> dict:
    path = SITE_DIR / "policies.json"
    # 并发首访只构建一次。导出换文件后，由下一次请求重建。
    with _index_lock:
        stat = path.stat()
        entries, facets, stats = _index(path, stat.st_ino, stat.st_mtime_ns, stat.st_size)
    terms = _norm(query.q).split()
    titles, others = [], []
    total = 0
    # 快照已经按有要点、日期倒序、uid 排好，只需将标题命中置顶。
    for e in entries:
        if ((query.domain and query.domain != e.row["domain"])
                or (query.party and query.party not in e.parties)
                or (query.form and query.form != e.form)):
            continue
        if not all(t in e.text for t in terms):
            continue
        total += 1
        group = titles if terms and all(t in e.title for t in terms) else others
        if len(group) < MAX_ROWS:
            group.append(e.row)
    return {"items": (titles + others)[:MAX_ROWS], "total": total, "facets": facets, "stats": stats}
