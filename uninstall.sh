#!/usr/bin/env bash
set -euo pipefail
BIN_DIR="${AI_COMPANY_BIN_DIR:-$HOME/.local/bin}"
LINK="$BIN_DIR/aioco"
if [[ -L "$LINK" ]]; then
  rm -f "$LINK"
  echo "Removed $LINK"
elif [[ -e "$LINK" ]]; then
  echo "$LINK exists but is not a symlink; not removing" >&2
  exit 1
else
  echo "No aioco symlink found at $LINK"
fi

echo "Project files and workspaces were not removed."
