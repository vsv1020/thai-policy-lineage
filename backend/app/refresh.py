"""入库 + 重新导出,同一容器里同一时刻只跑一份。

用在两个地方:
- 容器启动(backend/Dockerfile 的 CMD):先把 uvicorn 拉起来对外服务,这里在后台跑。
  原先是「入库 → 导出 → 才启动 uvicorn」,每次重建镜像整站 502 三到五分钟,
  2026-11 的 Search Console 报告里 23 次 5xx 全落在这些窗口里。页面文件(p/、zh-hant/、data/site)
  挂载在宿主机上、数据库是持久卷,旧的一份完全能先顶着,刷新完再原地替换。
- deploy/sync.sh 的「只有数据变动」分支:在运行中的容器里 exec 本模块。

两处可能撞在一起(刚重建完、后台刷新还没跑完时又来一次同步;或手动触发),
两份导出同时清空、改写同一批目录会互相踩坏,所以用文件锁串行:后来的等前一份做完再做。

    python -m app.refresh            # 入库 + 导出;任一步失败返回非零
"""
from __future__ import annotations

import fcntl
import logging
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Callable, Sequence

log = logging.getLogger("policy.refresh")

LOCK_PATH = Path(os.environ.get("REFRESH_LOCK", "/tmp/thai-policy-refresh.lock"))
STEPS = ("app.ingest", "app.export")


def _run_module(module: str) -> int:
    return subprocess.run([sys.executable, "-m", module]).returncode


def refresh(steps: Sequence[str] = STEPS, run: Callable[[str], int] = _run_module,
            lock_path: Path = LOCK_PATH) -> int:
    """拿到锁后依次跑各步,遇到失败就停;返回第一个非零退出码(全部成功为 0)。"""
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with open(lock_path, "w") as fh:
        t0 = time.monotonic()
        fcntl.flock(fh, fcntl.LOCK_EX)
        waited = time.monotonic() - t0
        if waited > 1:
            log.info("等另一份刷新做完,等了 %.0f 秒", waited)
        for module in steps:
            code = run(module)
            if code:
                log.error("刷新失败:%s 退出码 %s;网站继续用上一份页面与数据", module, code)
                return code
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")
    t0 = time.monotonic()
    code = refresh()
    if code == 0:
        log.info("入库与导出完成,用时 %.0f 秒", time.monotonic() - t0)
    return code


if __name__ == "__main__":
    sys.exit(main())
