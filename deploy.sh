#!/bin/sh
# Automatic deploy for mielesatelliteantenna.com
# Run by a cPanel cron job every 10 minutes. If GitHub has new changes,
# it pulls them and copies public/ into public_html. Otherwise it does nothing.

REPO="$HOME/repositories/miele-website"
LOG="$HOME/miele-deploy.log"

cd "$REPO" || exit 1
git fetch -q origin main || { echo "$(date '+%F %T') fetch failed" >> "$LOG"; exit 1; }

if [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ]; then
  exit 0   # nothing new
fi

git reset -q --hard origin/main
/bin/rsync -a --exclude='.git' public/ "$HOME/public_html/"
echo "$(date '+%F %T') deployed $(git log -1 --format='%h %s')" >> "$LOG"
