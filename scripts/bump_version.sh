#!/bin/bash
set -euo pipefail

VERSION_FILE="docs/version.js"

CURRENT_VERSION=$(sed -n 's/.*APP_VERSION *= *"\([0-9.]*\)".*/\1/p' "$VERSION_FILE")
if [ -z "$CURRENT_VERSION" ]; then
  echo "ERREUR: APP_VERSION introuvable dans $VERSION_FILE" >&2
  exit 1
fi
IFS='.' read -r MAJOR MINOR PATCH <<< "$CURRENT_VERSION"
NEW_VERSION="${MAJOR}.${MINOR}.$((PATCH + 1))"
DATA_DATE=$(TZ=America/Montreal date +"%Y-%m-%d")

cat > "$VERSION_FILE" <<EOV
var APP_VERSION = "${NEW_VERSION}";
var DATA_UPDATED_AT = "${DATA_DATE}";
EOV

echo "$NEW_VERSION"
