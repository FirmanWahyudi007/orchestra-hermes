#!/usr/bin/env bash
set -euo pipefail

REPO_URL="${AIOCO_REPO_URL:-https://github.com/FirmanWahyudi007/ai-company-agents}"
REF="${AIOCO_REF:-main}"
INSTALL_DIR="${AIOCO_INSTALL_DIR:-$HOME/.local/share/ai-company-agents}"
BIN_DIR="${AI_COMPANY_BIN_DIR:-$HOME/.local/bin}"
TMP="$(mktemp -d /tmp/aioco-online-XXXXXX)"

cleanup() {
  rm -rf "$TMP"
}
trap cleanup EXIT

need_cmd() {
  command -v "$1" >/dev/null 2>&1 || {
    echo "Missing required command: $1" >&2
    exit 1
  }
}

need_cmd tar
if command -v curl >/dev/null 2>&1; then
  DOWNLOAD=(curl -fsSL)
elif command -v wget >/dev/null 2>&1; then
  DOWNLOAD=(wget -qO-)
else
  echo "Missing required command: curl or wget" >&2
  exit 1
fi

ARCHIVE_URL="$REPO_URL/archive/refs/heads/$REF.tar.gz"
if [[ "$REF" =~ ^v?[0-9] ]]; then
  ARCHIVE_URL="$REPO_URL/archive/refs/tags/$REF.tar.gz"
fi

mkdir -p "$INSTALL_DIR" "$BIN_DIR"
echo "Downloading AI Company OS from $ARCHIVE_URL"
"${DOWNLOAD[@]}" "$ARCHIVE_URL" | tar -xz -C "$TMP"
SRC="$(find "$TMP" -mindepth 1 -maxdepth 1 -type d | head -n 1)"
if [[ -z "$SRC" ]]; then
  echo "Download/extract failed" >&2
  exit 1
fi

rm -rf "$INSTALL_DIR"
mkdir -p "$(dirname "$INSTALL_DIR")"
mv "$SRC" "$INSTALL_DIR"
chmod +x "$INSTALL_DIR/bin/aioco" "$INSTALL_DIR/install.sh" "$INSTALL_DIR/uninstall.sh" "$INSTALL_DIR/scripts/"* 2>/dev/null || true
ln -sfn "$INSTALL_DIR/bin/aioco" "$BIN_DIR/aioco"

cat <<EOF
AI Company OS installed online.

Install dir: $INSTALL_DIR
Command: $BIN_DIR/aioco
Version: $("$BIN_DIR/aioco" version 2>/dev/null || echo unknown)

If aioco is not found, add PATH:
  export PATH="$BIN_DIR:\$PATH"

Start:
  aioco init my-company
  cd my-company
  aioco doctor
  aioco model status
  AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run
  aioco dashboard

Update:
  curl -fsSL https://raw.githubusercontent.com/FirmanWahyudi007/ai-company-agents/main/install-online.sh | bash

Uninstall symlink only:
  $INSTALL_DIR/uninstall.sh
EOF
