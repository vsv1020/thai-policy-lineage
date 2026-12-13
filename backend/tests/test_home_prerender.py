"""首页正文只渲染一次。静态源数据、搜索入口和原文链接须与全库一致。"""
import json
import re
from pathlib import Path

import pytest

from app import analytics as A, seo
from app.db import session_scope

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def overview():
    with session_scope() as s:
        return A.overview(s)


def test_static_home_matches_exported_data():
    home = (ROOT / "index.html").read_text()
    data = json.loads((ROOT / "data/site/policies.json").read_text())
    for name, expected in seo.home_texts(data).items():
        assert expected and expected in home, name
    featured = [p for p in data["policies"] if p["featured"]]
    assert seo.render_home_feed(featured) in home
    assert sum(p["provenance"] == "cabinet_json" for p in featured) <= 2
    assert "条公报" not in seo.home_texts(data)["today-sub"]
    assert '<script src="js/echarts.min.js"' not in home
    assert all(p["source_url"] and seo.e(p["source_url"]) in home for p in featured)


def test_source_dates_are_independent():
    table = seo.source_table([{"provenance": k, "date": d} for k, d in [
        ("cabinet_json", "2026-12-08"), ("gazette_json", "2026-03-01"),
        ("gazette_json", "2026-04-22"), ("boi_web", "2026-11-24")]])
    assert re.search(r"皇家公报[^<]*</a></th><td>2026-04-22</td><td>2</td>", table)
    assert "2026-03-01" not in table and table.count("2026-12-08") == 1
    assert "税务厅新法" not in table and "<table" in table


def test_index_html_prerender_blocks(tmp_path, monkeypatch, overview):
    page = tmp_path / "index.html"
    blocks = "".join(f'<span id="{n}"><!-- seo:{n} x -->旧<!-- /seo:{n} --></span>'
                     for n in seo.home_texts(overview))
    page.write_text('<html lang="zh-CN"><head>\n<!-- seo:head x -->\n<!-- /seo:head -->\n</head><body>'
                    + blocks + '<div id="feed">\n<!-- seo:feed x -->\n旧\n<!-- /seo:feed -->\n</div>'
                    '<footer>\n<!-- seo:links x -->\n<!-- /seo:links -->\n</footer></body></html>', encoding="utf-8")
    monkeypatch.setattr(seo, "REPO_ROOT", tmp_path)
    assert seo.update_index_html([], [], {}, overview=overview)
    t = page.read_text(encoding="utf-8")
    for n, text in seo.home_texts(overview).items():
        assert f"<!-- seo:{n} x -->{text}<!-- /seo:{n} -->" in t, n
    assert "旧" not in t
    seo.update_index_html([], [], {}, overview=overview)
    assert page.read_text(encoding="utf-8") == t, "幂等"
