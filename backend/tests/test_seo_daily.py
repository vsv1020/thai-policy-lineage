"""Search Console 每日曝光:补齐空缺日、曝光断崖告警、按周汇总进日报。"""
from __future__ import annotations

import json
from datetime import date, timedelta

import httpx

from app import seo_monitor as M
from app.config import settings

SITE = settings.site_url
TODAY = date(2026, 12, 2)
END = TODAY - timedelta(days=3)


def _rows(series: dict[str, int]) -> list[dict]:
    return [{"keys": [d], "clicks": n // 40, "impressions": n, "ctr": 0, "position": 8.0} for d, n in series.items() if n]


def _series(days: int, f) -> dict[str, int]:
    return {(END - timedelta(days=days - 1 - i)).isoformat(): f(i) for i in range(days)}


def test_daily_fills_missing_days_with_zero():
    d = M.gsc_daily([{"keys": [END.isoformat()], "clicks": 2, "impressions": 30, "position": 7.26}], END, days=5)
    assert [x["date"] for x in d] == [(END - timedelta(days=4 - i)).isoformat() for i in range(5)]
    assert [x["impr"] for x in d] == [0, 0, 0, 0, 30] and d[-1]["pos"] == 7.3 and d[0]["pos"] is None


def test_visibility_drop_needs_a_real_fall_from_a_real_baseline():
    flat = M.gsc_daily(_rows(_series(90, lambda i: 20)), END)
    assert M.visibility_drop(flat) is None
    cliff = M.gsc_daily(_rows(_series(90, lambda i: 20 if i < 83 else 8)), END)   # 最近 7 天 20 → 8
    drop = M.visibility_drop(cliff)
    assert drop == {"recent_median": 8.0, "base_median": 20.0, "drop_pct": 60,
                    "since": (END - timedelta(days=6)).isoformat()}
    mild = M.gsc_daily(_rows(_series(90, lambda i: 20 if i < 83 else 15)), END)   # 降 25%,不到 30%
    assert M.visibility_drop(mild) is None
    tiny = M.gsc_daily(_rows(_series(90, lambda i: 4 if i < 83 else 0)), END)     # 基线日均不到 5,不判断
    assert M.visibility_drop(tiny) is None


def test_weekly_sums_start_on_monday():
    d = M.gsc_daily(_rows(_series(10, lambda i: 10)), END, days=10)
    w = M.weekly(d)
    assert all(date.fromisoformat(x["week"]).weekday() == 0 for x in w)
    assert sum(x["days"] for x in w) == 10 and sum(x["impr"] for x in w) == 100


def test_gsc_reports_daily_series_metrics_and_drop(monkeypatch):
    monkeypatch.setattr(M, "gsc_token", lambda raw: "tok")
    series = _series(90, lambda i: 20 if i < 83 else 6)
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        u = str(req.url)
        if "searchAnalytics" in u:
            body = json.loads(req.content)
            seen.append(body["dimensions"])
            if body["dimensions"] == ["date"]:
                assert body["endDate"] == END.isoformat()
                assert body["startDate"] == (END - timedelta(days=89)).isoformat()
                return httpx.Response(200, json={"rows": _rows(series)})
            return httpx.Response(200, json={"rows": [{"keys": ["x"], "clicks": 1, "impressions": 10,
                                                        "ctr": 0.1, "position": 8.0}]})
        if u.endswith("/sitemaps"):
            return httpx.Response(200, json={"sitemap": []})
        return httpx.Response(200, json={})

    rep = M.Report(SITE, TODAY)
    with httpx.Client(transport=httpx.MockTransport(handler)) as c:
        out = M.gsc(c, rep, {"GSC_SERVICE_ACCOUNT_JSON": "x"}, [SITE + "/"], f"{SITE}/sitemap.xml", {}, False, 0)
    assert any(i["code"] == "gsc_clicked_missing" and "1 个入口" in i["msg"] for i in rep.issues)
    assert ["date"] in seen and len(out["daily"]) == 90
    assert rep.metrics["gsc_impr_7d_avg"] == 6.0 and rep.metrics["gsc_impr_prev21_avg"] == 20.0
    issue = {i["code"]: i for i in rep.issues}["gsc_visibility_drop"]
    assert issue["level"] == "warn" and "低 70%" in issue["msg"] and "中位数" in issue["msg"]
    md = M.render_md(dict(rep.to_dict(), sections={"gsc": out}), None)
    assert "## Google 每周曝光(近 90 天" in md and "Google 日均曝光(近 7 天)" in md


# 2026-11 的真实曲线(Search Console 每日曝光,11-02…11-29):大批放出页面后两天尖峰,随后断崖。
# 均值算法被尖峰盖住(近 7 天均值 37 > 之前 12),中位数能抓到
REAL_NOV = [12, 14, 11, 14, 4, 0, 3, 17, 6, 13, 10, 8, 5, 7, 15, 9, 10, 13, 19, 20, 43,
            106, 119, 26, 4, 2, 1, 3]


def test_spike_then_cliff_after_bulk_launch_is_caught():
    end = date(2026, 11, 29)
    daily = M.gsc_daily(_rows({(end - timedelta(days=len(REAL_NOV) - 1 - i)).isoformat(): n
                               for i, n in enumerate(REAL_NOV)}), end, days=len(REAL_NOV))
    assert sum(x["impr"] for x in daily[-7:]) / 7 > sum(x["impr"] for x in daily[:21]) / 21, "均值会漏报"
    drop = M.visibility_drop(daily)
    assert drop == {"recent_median": 4, "base_median": 11, "drop_pct": 64, "since": "2026-11-23"}


def test_google_focus_compares_equal_weeks_per_language():
    def handler(req):
        body = json.loads(req.content)
        assert body["dimensions"] == ["date", "page"]
        assert body["startDate"] == (END - timedelta(days=13)).isoformat()
        pattern = body["dimensionFilterGroups"][0]["filters"][0]["expression"]
        import re
        assert re.fullmatch(pattern, SITE + "/zh-hant/p/t/land-use.html")
        assert not re.fullmatch(pattern, SITE + "/p/t/boi.html?param=x")
        return httpx.Response(200, json={"rows": [
            {"keys": [(END - timedelta(days=n)).isoformat(), SITE + path],
             "impressions": i, "clicks": 1} for n, path, i in [
                (7, "/p/t/boi.html", 10), (6, "/p/t/boi.html", 4),
                (0, "/p/t/boi.html", 3), (2, "/zh-hant/p/t/boi.html", 8)]]})

    with httpx.Client(transport=httpx.MockTransport(handler)) as c:
        data = M.focus_traffic(c, "https://example.test/report", {}, SITE, END)
    pages = {r["path"]: r for r in data["pages"]}
    assert len(pages) == 12
    assert "zh-hant/p/guide/boi-faq.html" in pages
    assert pages["p/t/boi.html"] == dict(path="p/t/boi.html", prev_impr=10, prev_clicks=1, impr=7, clicks=2)
    assert pages["zh-hant/p/t/boi.html"]["impr"] == 8
    assert pages["p/guide/boi-local-content.html"]["clicks"] == 0
