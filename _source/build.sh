#!/usr/bin/env bash
# يبني الموقع من ملفات التصميم في _source/canvas.
# الاستخدام (من جذر المستودع): bash _source/build.sh
# يحتاج: Node.js 18+ و Python 3 مع مكتبة Pillow.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cp "$ROOT"/_source/canvas/*.dc.html "$TMP"/
cp -r "$ROOT"/images "$TMP"/images
# 1) تطبيق ملف المحتوى على نسخة مؤقتة من التصميم (أي خطأ يوقف البناء)
python3 "$ROOT/_source/tools/content.py" apply "$TMP/Main.dc.html" "$ROOT/المحتوى.txt"
export FAB_BUILT="$TMP/built.json"
node "$ROOT/_source/tools/build.mjs" "$TMP" "$ROOT"
python3 "$ROOT/_source/tools/assemble.py" "$TMP" "$ROOT"
cp "$ROOT/_source/tools/main.js" "$ROOT/js/main.js"
echo "تم بناء الموقع."
