"""容器启动 / 同步时的入库 + 导出(app.refresh):带锁串行,失败即停。"""
from __future__ import annotations

import threading
import time
from pathlib import Path

from app import refresh as R

ROOT = Path(__file__).resolve().parents[2]


def test_runs_steps_in_order_and_stops_at_first_failure(tmp_path):
    seen = []
    assert R.refresh(run=lambda m: seen.append(m) or 0, lock_path=tmp_path / "l") == 0
    assert seen == ["app.ingest", "app.export"]
    seen.clear()
    assert R.refresh(run=lambda m: seen.append(m) or (3 if m == "app.ingest" else 0), lock_path=tmp_path / "l") == 3
    assert seen == ["app.ingest"], "入库失败就不导出,网站继续用上一份页面"


def test_concurrent_refreshes_do_not_overlap(tmp_path):
    """容器启动时的后台刷新还没跑完、sync.sh 又来一次:后来的等前一份做完,两份导出不交叉改写目录。"""
    events, lock = [], tmp_path / "refresh.lock"

    def slow(name):
        def run(module):
            events.append((name, module, "start"))
            time.sleep(0.15)
            events.append((name, module, "end"))
            return 0
        return run

    threads = [threading.Thread(target=R.refresh, kwargs={"run": slow(n), "lock_path": lock}) for n in "ab"]
    for t in threads:
        t.start()
        time.sleep(0.02)
    for t in threads:
        t.join()
    first, second = events[:4], events[4:]
    assert {e[0] for e in first} == {"a"} and {e[0] for e in second} == {"b"}, events


def test_container_serves_before_refreshing():
    """Dockerfile 先拉起 uvicorn、刷新放后台;sync.sh 的数据分支走同一个带锁入口;compose 开 init 回收子进程。"""
    cmd = [x for x in (ROOT / "backend" / "Dockerfile").read_text().splitlines() if x.startswith("CMD")][0]
    assert "(python -m app.refresh &);" in cmd and "exec uvicorn" in cmd, \
        "刷新要先成为孤儿(子 shell 里放后台)才会被 init 回收;直接 & 后 exec 会挂在 uvicorn 下成僵尸"
    assert "app.ingest &&" not in cmd, "不能再等入库导出做完才启动网站"
    assert "exec -T app python -m app.refresh" in (ROOT / "deploy" / "sync.sh").read_text()
    import re
    compose = (ROOT / "docker-compose.yml").read_text()
    app_block = re.search(r"^  app:\n(.*?)(?=^  \S|^\S|\Z)", compose, re.S | re.M).group(1)
    assert re.search(r"^    init: true$", app_block, re.M)


def test_image_ships_every_exported_directory():
    """网站先启动、刷新在后台:对外目录要么打进镜像、要么挂载自宿主机,否则重建后刷新完成前整个目录都是 404。

    zh-hant/ 与 feed/ 曾经两样都不是:每次代码上线(重建镜像)后繁体版有几分钟全部 404,爬虫照样来抓。"""
    import re
    from app.main import PUBLIC_DIRS, REPO_ROOT
    docker = (ROOT / "backend" / "Dockerfile").read_text()
    copied = set()
    for line in docker.splitlines():
        if line.startswith("COPY "):
            *srcs, _dest = line.split()[1:]
            copied.update(s.strip("/") for s in srcs)
    mounted = set(re.findall(r"^\s+- \./([\w/-]+):/srv/", (ROOT / "docker-compose.yml").read_text(), re.M))
    for prefix, directory in PUBLIC_DIRS.items():
        rel = directory.relative_to(REPO_ROOT).as_posix()
        top = rel.split("/")[0]
        assert {rel, top} & (copied | mounted), f"{prefix} 对应的 {rel}/ 既没打进镜像也没挂载:重建后会暂时 404"
