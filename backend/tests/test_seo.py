# -*- coding: utf-8 -*-
"""SEO 落地页:每条可呈现政策一页、无需 JS 可读、不泄露内部字段、导出可重复。"""
from __future__ import annotations

import json
import re

import pytest

from app import seo


@pytest.fixture(scope="module")
def built(tmp_path_factory, monkeypatch_module):
    root = tmp_path_factory.mktemp("site")
    (root / "config").mkdir()
    (root / "config" / "ads.json").write_text(json.dumps(
        {"enabled": False, "adsense": {"client": "ca-pub-123"}}), encoding="utf-8")
    site = root / "data" / "site"; site.mkdir(parents=True)
    monkeypatch_module.setattr(seo, "PAGES_DIR", root / "p")
    monkeypatch_module.setattr(seo, "REPO_ROOT", root)
    monkeypatch_module.setattr(seo, "SITE_DIR", site)
    monkeypatch_module.setattr(seo, "ADS_CONFIG", root / "config" / "ads.json")
    from app.db import session_scope
    with session_scope() as s:
        stats = seo.build(s)
    return root, stats


@pytest.fixture(scope="module")
def monkeypatch_module():
    mp = pytest.MonkeyPatch()
    yield mp
    mp.undo()


def test_one_page_per_presentable_document(built, session):
    from sqlalchemy import func, select
    from app.models import Document
    root, stats = built
    n = session.scalar(select(func.count(Document.uid)))
    pages = [p for p in (root / "p").glob("*.html") if p.name not in ("index.html", "404.html")]
    assert len(pages) == n


def test_page_readable_without_js(built):
    """爬虫不跑 JS:标题、摘要、免责声明都必须直接在 HTML 里。"""
    root, _ = built
    html = (root / "p" / "th-mol-20250701-minwage-14.html").read_text(encoding="utf-8")
    assert "400 泰铢" in html
    assert "非官方翻译" in html
    assert 'rel="canonical"' in html
    assert '"@type": "Legislation"' in html


def test_pages_never_claim_unverified_as_verified(built):
    root, _ = built
    for p in (root / "p").glob("th-*.html"):
        t = p.read_text(encoding="utf-8")
        assert "未经人工复核" not in t, "前台不再单独标注复核状态"
        assert "非官方翻译" in t, "免责声明必须在每个落地页上"


def test_sitemap_lists_every_page(built):
    root, stats = built
    sm = (root / "sitemap.xml").read_text(encoding="utf-8")
    assert sm.count("<url>") == stats["sitemap_urls"]
    assert "/api/" not in sm


def test_robots_points_to_sitemap(built):
    root, _ = built
    assert "Sitemap:" in (root / "robots.txt").read_text(encoding="utf-8")


def test_ads_txt_only_with_adsense_client(built):
    root, _ = built
    assert (root / "ads.txt").read_text().startswith("google.com, pub-123, DIRECT")


def test_no_internal_fields_leak(built):
    """落地页是公开的:不能带出 note 以外的内部运维字段。"""
    root, _ = built
    for p in (root / "p").glob("*.html"):
        t = p.read_text(encoding="utf-8")
        assert "enriched_by" not in t and "run_at" not in t
        assert not re.search(r"sk-ant-", t)


def test_build_is_reproducible(built):
    root, _ = built
    before = {p.name: p.read_bytes() for p in (root / "p").glob("*.html")}
    from app.db import session_scope
    with session_scope() as s:
        seo.build(s)
    after = {p.name: p.read_bytes() for p in (root / "p").glob("*.html")}
    assert before == after, "同样的数据两次导出必须逐字节一致,否则 CI 漂移检查会误报"


def test_sync_dir_keeps_directory_itself(tmp_path):
    """生产环境 p/ 是 docker 挂载点:只能换内容,删目录本身会 EBUSY 让容器起不来。"""
    d = tmp_path / "p"
    (d / "sub").mkdir(parents=True)
    (d / "old").mkdir()
    (d / "stale.html").write_text("x")
    (d / "old" / "gone.html").write_text("x")
    (d / "sub" / "x.html").write_text("x")
    ino = d.stat().st_ino
    seo.sync_dir(d, {"a.html": "甲", "sub/x.html": "y"})
    assert d.is_dir() and d.stat().st_ino == ino, "目录本身必须保留(同一个 inode)"
    assert sorted(str(p.relative_to(d)) for p in d.rglob("*")) == ["a.html", "sub", "sub/x.html"]
    assert (d / "a.html").read_text(encoding="utf-8") == "甲" and (d / "sub" / "x.html").read_text() == "y"
    seo.sync_dir(d, {})
    assert d.is_dir() and list(d.iterdir()) == []


def test_sync_dir_never_leaves_a_page_missing(monkeypatch, tmp_path):
    """站点在服务时重新导出:已有的页面在整个过程中必须一直读得到(原先先清空再写,中途是 404)。"""
    d = tmp_path / "p"
    d.mkdir()
    (d / "a.html").write_text("old")
    (d / "b.html").write_text("same")
    stat_b = (d / "b.html").stat()
    seen = []
    real = seo.os.replace

    def replace(src, dst):
        seen.append(sorted(p.name for p in d.glob("[!.]*.html")))
        real(src, dst)

    monkeypatch.setattr(seo.os, "replace", replace)
    seo.sync_dir(d, {"a.html": "new", "b.html": "same", "c.html": "c"})
    assert seen and all({"a.html", "b.html"} <= set(names) for names in seen)
    assert (d / "a.html").read_text() == "new"
    after_b = (d / "b.html").stat()
    assert (after_b.st_ino, after_b.st_mtime_ns) == (stat_b.st_ino, stat_b.st_mtime_ns), "内容没变的文件不重写"
    assert not list(d.glob(".*")), "不留临时文件"


def test_build_never_removes_pages_dir(monkeypatch, tmp_path):
    """build() 不得对 PAGES_DIR 本身调用 rmtree / rmdir。"""
    import shutil
    pages = tmp_path / "p"
    pages.mkdir()
    real = shutil.rmtree

    def guarded(path, *a, **kw):
        assert str(path) != str(pages), "不能删除挂载点目录本身"
        return real(path, *a, **kw)
    monkeypatch.setattr(seo.shutil, "rmtree", guarded)
    monkeypatch.setattr(seo, "PAGES_DIR", pages)
    monkeypatch.setattr(seo, "REPO_ROOT", tmp_path)
    site = tmp_path / "site"; site.mkdir()
    monkeypatch.setattr(seo, "SITE_DIR", site)
    from app.db import session_scope
    with session_scope() as s:
        seo.build(s)
        seo.build(s)                      # 第二次:目录里已有文件
    assert any(pages.glob("*.html"))


def test_directory_names_country_and_freshness():
    """目录页:H1 与 <title> 同名且写明泰国;描述开头是条数与最新日期(行的顺序不影响)。"""
    rows = [("税务", "2026-12-01", "TH-A-1", "甲"), ("签证居留", "2026-12-22", "TH-B-2", "乙")]
    t = seo.render_index(rows)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", t).group(1)
    assert h1 == "泰国政策中文目录"
    assert re.search(r"<title>(.*?)</title>", t).group(1).startswith(h1)
    desc = re.search(r'<meta name="description" content="(.*?)"', t).group(1)
    assert desc.startswith("2 条泰国") and "最新一条 2026-12-22" in desc
    assert "None" not in seo.render_index([]) and "最新一条" not in seo.render_index([])
