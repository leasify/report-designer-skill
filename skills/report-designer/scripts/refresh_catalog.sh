#!/usr/bin/env bash
# Bygger om kodkatalogen och mallreferenserna ur Leasify App.
#
#   scripts/refresh_catalog.sh [sökväg till appen, standard ~/dev/app]
#
# Kräver en fungerande lokal app (php artisan) med de globala mallarna i
# databasen. Läser bara ur appen. Kör efter att koder, språkfiler eller de
# globala mallarna har ändrats, och granska sedan diffen i references/.
set -euo pipefail

APP="${1:-$HOME/dev/app}"
HERE="$(cd "$(dirname "$0")" && pwd)"
DUMP="$(mktemp -d)"
trap 'rm -rf "$DUMP"' EXIT

if [ ! -f "$APP/artisan" ]; then
    echo "Hittar inte Leasify App i $APP" >&2
    exit 1
fi

(cd "$APP" && REPORT_DESIGNER_DUMP="$DUMP" php artisan tinker --execute="require '$HERE/dump_app_data.php';")
python3 "$HERE/build_catalog.py" "$DUMP" "$HERE/../references"
