# 一个进程同时提供 API 与静态原型站。
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    TZ=Asia/Bangkok

WORKDIR /srv

# 先装依赖,让代码改动不失效 layer 缓存
COPY backend/requirements.txt /srv/backend/requirements.txt
RUN pip install --no-cache-dir -r /srv/backend/requirements.txt \
    && pip install --no-cache-dir 'psycopg[binary]>=3.2'

# 静态站(index.html / css / js)与数据层都要在镜像里 —— app.main 会把仓库根挂成静态目录
COPY index.html /srv/index.html
COPY css /srv/css
COPY js /srv/js
COPY data /srv/data
COPY config /srv/config
COPY p /srv/p
# feed/ 与 zh-hant/ 也是导出产物,同样要打进镜像:它们没挂载到宿主机,漏掉的话每次重建镜像后目录是空的,
# 后台刷新写完之前(几分钟)整个繁体版和各领域订阅都是 404(2026-12-10 重建后 Bingbot 在 /zh-hant/p/ 抓到 404)
COPY feed /srv/feed
COPY zh-hant /srv/zh-hant
COPY sitemap.xml robots.txt privacy.html about.html admin.html favicon.svg feed.xml llms.txt llms-full.txt /srv/
COPY assets /srv/assets
COPY tools /srv/tools
COPY backend /srv/backend

RUN mkdir -p /srv/var

WORKDIR /srv/backend
EXPOSE 8000

# 启动时先对外服务,入库(建表 + 载入事实层,幂等)与重新导出派生产物放到后台(app/refresh.py,带锁)。
# 原先等两步做完才启动 uvicorn,每次重建镜像整站 502 三到五分钟;页面文件挂载在宿主机、
# 数据库是持久卷,上一份先顶着,刷新完原地替换。刷新失败只记日志,网站继续用上一份
# 刷新多套一层子 shell:子 shell 立刻退出,刷新进程成了孤儿归 docker-init(compose 的 init: true)接管,
# 跑完会被回收。直接 `… & exec uvicorn` 的话它的父进程是 uvicorn,不回收,每次启动留下一个僵尸进程
CMD ["sh", "-c", "(python -m app.refresh &); exec uvicorn app.main:app --host 0.0.0.0 --port 8000"]
