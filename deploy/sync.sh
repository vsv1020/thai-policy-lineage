#!/bin/sh
# 每小时由 cron 调用:把 GitHub 上的最新数据/代码同步到服务器。
# 采集由 GitHub Actions 负责(每天曼谷 07:23),服务器只拉取,不自己采集、不提交。
set -eu
cd "$(dirname "$0")/.."
BRANCH="${BRANCH:-main}"
DC="docker compose -f docker-compose.yml"

git fetch -q origin "$BRANCH"
OLD=$(git rev-parse HEAD)
NEW=$(git rev-parse "origin/$BRANCH")
[ "$OLD" = "$NEW" ] && exit 0

# 派生文件(data/site、p/、feed/、zh-hant/)会被服务器按自己的 SITE_URL 重新导出,本地改动直接丢弃即可;
# .env 是未跟踪文件,reset 不会动它
git reset -q --hard "origin/$BRANCH"
echo "$(date '+%F %T') 同步 ${OLD%"${OLD#???????}"} → ${NEW%"${NEW#???????}"}"

CHANGED=$(git diff --name-only "$OLD" "$NEW")
# 只有每日 SEO 日报(data/seo/)变了:文件已随 data/ 挂载进容器,后台直接能读,不用重新导出
if ! echo "$CHANGED" | grep -qv '^data/seo/'; then
  echo "只有 SEO 日报变动,无需处理"
  exit 0
fi

if echo "$CHANGED" | grep -qvE '^(data/|p/|feed/|zh-hant/|sitemap\.xml$|robots\.txt$|feed\.xml$|llms(-full)?\.txt$|index\.html$|privacy\.html$|about\.html$)'; then
  echo "代码有变动,重建镜像"
  # 重建失败时把 HEAD 退回同步前的版本并非零退出:否则 HEAD 已是新版本,
  # 下一小时会判「无变化」直接退出,新代码永远不会再试着上线
  if ! $DC up -d --build --remove-orphans; then
    git reset -q --hard "$OLD"
    echo "$(date '+%F %T') 重建失败,已退回 ${OLD%"${OLD#???????}"},下一小时重试" >&2
    exit 1
  fi
else
  echo "只有数据变动,重新入库并导出"
  # index.html / privacy.html 打在镜像里、没挂载:先拷进容器,导出会重写其中的 SEO 受管区块
  $DC cp index.html app:/srv/index.html && $DC cp privacy.html app:/srv/privacy.html && $DC cp about.html app:/srv/about.html
  # app.refresh = 入库 + 导出,带锁:刚重建完、容器启动时的后台刷新还没跑完的话,等它做完再做
  $DC exec -T app python -m app.refresh
fi
