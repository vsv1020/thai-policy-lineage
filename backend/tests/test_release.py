"""分批放出:还没放出的政策页 / 周汇总页 noindex 且不进 sitemap;繁体整体不收录时不写 hreflang;
每天按领域优先级放一批,同一天不重复,日报报告曝光下降时暂停。"""
from __future__ import annotations

import json
import re
from datetime import date

import pytest
from sqlalchemy import select

from app import release as R, seo
from app.config import settings
from app.db import session_scope
from app.models import Document

from .test_hant import INDEX, STATIC

SITE = settings.site_url


def _uids():
    with session_scope() as s:
        return sorted(d.uid for d in s.scalars(select(Document)).all())


def test_policy_rules():
    p = R.IndexPolicy(frozenset({"p/th-a.html", "p/week/2026-W01.html"}), hant=False, site=SITE)
    assert p.indexable(f"{SITE}/p/th-a.html") and not p.indexable(f"{SITE}/p/th-b.html")
    assert p.indexable(f"{SITE}/p/week/2026-W01.html") and not p.indexable(f"{SITE}/p/week/2026-W02.html")
    for hub in ("", "p/index.html", "p/week/index.html", "p/topic/tax.html", "p/t/boi.html", "p/who/x.html",
                "p/guide/royal-gazette.html", "about.html"):
        assert p.indexable(f"{SITE}/{hub}"), hub
    assert not p.indexable(f"{SITE}/zh-hant/") and not p.indexable(f"{SITE}/zh-hant/p/th-a.html")
    both = R.IndexPolicy(frozenset({"p/th-a.html"}), hant=True, site=SITE)
    assert both.indexable(f"{SITE}/zh-hant/p/th-a.html") and not both.indexable(f"{SITE}/zh-hant/p/th-b.html")
    assert R.OPEN.indexable(f"{SITE}/zh-hant/p/th-zzz.html"), "没有状态文件时不控制"


def test_missing_file_means_open(tmp_path):
    assert R.load(tmp_path / "none.json") is R.OPEN
    with session_scope() as s:
        assert R.advance(s, date(2026, 12, 3), path=tmp_path / "none.json") == []


def _state(tmp_path, **kw):
    p = tmp_path / R.FILE_NAME
    p.write_text(json.dumps({"baseline": [], "released": {}, "hant": False, "per_day": 2,
                             "priority_domains": [], **kw}), encoding="utf-8")
    return p


def test_advance_is_ordered_capped_and_once_a_day(tmp_path):
    with session_scope() as s:
        cands = R.candidates(s, ["tax"])
        p = _state(tmp_path, priority_domains=["tax"])
        first = R.advance(s, date(2026, 12, 3), path=p, latest=tmp_path / "no-report.json")
        assert len(first) == 2
        order = sorted(cands, key=lambda c: (c.tier, R._neg(c.sort_date), c.rel))
        assert first == [c.rel for c in order[:2]], "按领域档位、再按日期新的在前"
        assert R.advance(s, date(2026, 12, 3), path=p, latest=tmp_path / "x") == [], "同一天只放一次"
        second = R.advance(s, date(2026, 12, 4), path=p, latest=tmp_path / "x")
        assert len(second) == 2 and not set(first) & set(second)
    saved = json.loads(p.read_text(encoding="utf-8"))
    assert saved["released"] == {"2026-12-03": first, "2026-12-04": second}
    weeks = [c for c in cands if c.rel.startswith("p/week/")]
    assert all(w.tier > max(c.tier for c in cands if not c.rel.startswith("p/week/")) for w in weeks), \
        "周汇总排在所有政策页之后"


def test_advance_pauses_while_impressions_drop(tmp_path):
    report = tmp_path / "latest.json"
    report.write_text(json.dumps({"issues": [{"code": "gsc_visibility_drop", "msg": "曝光低 64%"}]}),
                      encoding="utf-8")
    p = _state(tmp_path)
    with session_scope() as s:
        assert R.advance(s, date(2026, 12, 3), path=p, latest=report) == []
        assert "2026-12-03" not in json.loads(p.read_text())["released"], "暂停的那天不记账,恢复后照常放"
        assert len(R.advance(s, date(2026, 12, 3), path=p, latest=report, force=True)) == 2


@pytest.fixture(scope="module")
def gated_site(tmp_path_factory):
    """只有第一条政策在 baseline 里、繁体不收录的一次真实导出。"""
    root = tmp_path_factory.mktemp("release")
    (root / "data" / "site").mkdir(parents=True)
    (root / "index.html").write_text(INDEX, encoding="utf-8")
    for f, t in (("about.html", "怎么用本站"), ("privacy.html", "隐私政策")):
        (root / f).write_text(STATIC.format(t=t, f=f), encoding="utf-8")
    keep = f"p/{seo.slug(_uids()[0])}.html"
    state = root / R.FILE_NAME
    state.write_text(json.dumps({"baseline": [keep], "released": {}, "hant": False, "per_day": 40,
                                 "priority_domains": []}), encoding="utf-8")
    mp = pytest.MonkeyPatch()
    mp.setattr(seo, "PAGES_DIR", root / "p")
    mp.setattr(seo, "REPO_ROOT", root)
    mp.setattr(seo, "SITE_DIR", root / "data" / "site")
    mp.setattr(seo, "ADS_CONFIG", root / "none.json")
    mp.setattr(R, "release_path", lambda: state)
    with session_scope() as s:
        seo.build(s)
    yield root, keep
    mp.undo()


def _robots(path):
    return re.search(r'<meta name="robots" content="([^"]*)"', path.read_text(encoding="utf-8")).group(1)


def test_unreleased_pages_are_noindex_and_left_out_of_the_sitemap(gated_site):
    root, keep = gated_site
    sitemap = (root / "sitemap.xml").read_text(encoding="utf-8")
    locs = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
    policies = sorted(p for p in (root / "p").glob("th-*.html"))
    assert len(policies) > 1
    for f in policies:
        rel = f"p/{f.name}"
        if rel == keep:
            assert _robots(f).startswith("index") and f"{SITE}/{rel}" in locs
        else:
            assert _robots(f).startswith("noindex") and f"{SITE}/{rel}" not in locs, rel
    assert f"{SITE}/" in locs and f"{SITE}/p/index.html" in locs, "导航页照常收录"
    assert not any("/zh-hant" in u for u in locs), "繁体不参与收录时不进 sitemap"


def test_traditional_pages_noindex_and_no_hreflang(gated_site):
    root, keep = gated_site
    hant = root / "zh-hant"
    for rel in ("index.html", "p/index.html", keep, "about.html", "privacy.html"):
        t = (hant / rel).read_text(encoding="utf-8")
        assert re.search(r'<meta name="robots" content="noindex', t), rel
    for f in (root / keep, root / "index.html", root / "about.html", root / "p" / "index.html"):
        t = f.read_text(encoding="utf-8")
        assert 'hreflang="zh-Hant" href=' not in t.split("</head>")[0], f"{f.name}:不指向 noindex 的繁体页"
    assert 'class="lang-switch"' in (root / keep).read_text(encoding="utf-8"), "页头的语言切换照常可用"


def test_audit_accepts_missing_hreflang_only_while_traditional_is_not_indexed(gated_site):
    """繁体版整体 noindex 时页面有意不写 hreflang:日报体检不该报「hreflang 不全」;写了一半仍要报。"""
    from app import seo_monitor as M
    root, keep = gated_site
    t = (root / keep).read_text(encoding="utf-8")
    url = f"{SITE}/{keep}"
    assert "hreflang 不全(应有 zh-Hans / zh-Hant / x-default 三条)" in M.audit_html(url, t, {})["problems"]
    assert M.audit_html(url, t, {}, expect_hreflang=False)["problems"] == []
    half = t.replace("</head>", f'<link rel="alternate" hreflang="zh-Hans" href="{url}">\n</head>', 1)
    assert any("hreflang 不全" in p for p in M.audit_html(url, half, {}, expect_hreflang=False)["problems"])


def test_selected_hant_paths_still_require_released_original(tmp_path):
    p = _state(tmp_path, baseline=["p/th-a.html"],
               hant_paths=["", "p/t/boi.html", "p/th-a.html", "p/th-b.html"])
    policy = R.load(p)
    token = seo._INDEX.set(policy)
    try:
        for rel in ("", "p/t/boi.html", "p/th-a.html", "p/th-b.html", "about.html"):
            live = rel in ("", "p/t/boi.html", "p/th-a.html")
            hans, hant = f"{SITE}/{rel}", f"{SITE}/zh-hant/{rel}"
            assert policy.indexable(hant) == live
            links = seo.hreflang_links(hans)
            with seo._variant(True):
                assert links == seo.hreflang_links(hant)
            assert links.count('rel="alternate"') == (3 if live else 0)
    finally:
        seo._INDEX.reset(token)


def test_curated_originals_do_not_open_other_hant_pages(tmp_path):
    path = _state(tmp_path, curated=["p/th-a.html", "p/th-b.html"],
                  hant_paths=["p/th-a.html", "p/th-c.html"])
    policy = R.load(path)
    assert policy.indexable(SITE + "/p/th-b.html")
    assert policy.indexable(SITE + "/zh-hant/p/th-a.html")
    assert not policy.indexable(SITE + "/zh-hant/p/th-b.html")
    assert not policy.indexable(SITE + "/zh-hant/p/th-c.html")
