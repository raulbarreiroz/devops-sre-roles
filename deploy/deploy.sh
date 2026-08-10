#!/usr/bin/env bash
# Deploy a Node API onto a single Ubuntu VPS.
# Tested on 22.04 with nginx + systemd already installed.
set -euo pipefail

APP_NAME="catalog-api"
APP_USER="deploy"
APP_DIR="/var/www/${APP_NAME}"
REPO_URL="${REPO_URL:-git@github.com:example/catalog-api.git}"
BRANCH="${BRANCH:-main}"
NODE_ENV="${NODE_ENV:-production}"
HEALTH_URL="${HEALTH_URL:-http://127.0.0.1:3000/healthz}"

log() { printf '[%s] %s\n' "$(date -u +%H:%M:%S)" "$*"; }
die() { log "ERROR: $*"; exit 1; }

[[ "$(id -u)" -eq 0 ]] || die "run as root (or with sudo)"

id "$APP_USER" &>/dev/null || useradd --system --create-home --shell /usr/sbin/nologin "$APP_USER"

if [[ ! -d "$APP_DIR/.git" ]]; then
  log "cloning $REPO_URL"
  mkdir -p "$APP_DIR"
  git clone --branch "$BRANCH" --depth 1 "$REPO_URL" "$APP_DIR"
  chown -R "$APP_USER:$APP_USER" "$APP_DIR"
else
  log "pulling $BRANCH"
  sudo -u "$APP_USER" git -C "$APP_DIR" fetch --depth 1 origin "$BRANCH"
  sudo -u "$APP_USER" git -C "$APP_DIR" reset --hard "origin/$BRANCH"
fi

cd "$APP_DIR"

if [[ -f package-lock.json ]]; then
  sudo -u "$APP_USER" npm ci --omit=dev
else
  sudo -u "$APP_USER" npm install --omit=dev
fi

# optional build step — skip quietly if script missing
if npm run | grep -q ' build'; then
  sudo -u "$APP_USER" npm run build
fi

install -m 644 "$(dirname "$0")/catalog-api.service" /etc/systemd/system/${APP_NAME}.service
systemctl daemon-reload
systemctl enable --now "$APP_NAME"

# give node a moment before health check
for i in {1..20}; do
  if curl -fsS "$HEALTH_URL" >/dev/null; then
    log "health check ok"
    break
  fi
  [[ $i -eq 20 ]] && die "app did not become healthy"
  sleep 1
done

log "reload nginx if present"
if systemctl is-active --quiet nginx; then
  nginx -t && systemctl reload nginx
fi

log "deploy finished → $(systemctl is-active "$APP_NAME")"
