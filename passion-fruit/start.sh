#!/usr/bin/env bash
# باشن فروت: تشغيل الموقع على Termux مع رابط مؤقت من Cloudflare
# الاستعمال:  bash start.sh        (موقع + رابط Cloudflare)
#             bash start.sh local  (على الجوال بس، بدون رابط)
cd "$(dirname "$0")" || exit 1
PORT="${PORT:-8080}"

need() { command -v "$1" >/dev/null 2>&1 || { echo "عم نزّل $2 ..."; pkg install -y "$2" || exit 1; }; }
need python python

python -m http.server "$PORT" --bind 127.0.0.1 --directory site >/dev/null 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT INT TERM
sleep 1
echo "الموقع شغال على الجوال: http://localhost:$PORT"

if [ "$1" = "local" ]; then
  echo "اضغط Ctrl+C لتسكّر."
  wait $SRV
  exit 0
fi

need cloudflared cloudflared
echo "عم نفتح رابط مؤقت من Cloudflare، استنى ثواني ..."
cloudflared tunnel --no-autoupdate --url "http://localhost:$PORT" 2>&1 | while IFS= read -r line; do
  url=$(printf '%s' "$line" | grep -o 'https://[a-z0-9-]*\.trycloudflare\.com')
  if [ -n "$url" ]; then
    echo ""
    echo "======================================"
    echo " رابط الموقع:  $url"
    echo "======================================"
    echo "الرابط شغال طول ما Termux مفتوح. اضغط Ctrl+C لتسكّر."
  fi
done
