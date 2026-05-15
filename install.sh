#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="${AI_COMPANY_BIN_DIR:-$HOME/.local/bin}"
LINK="$BIN_DIR/aioco"

mkdir -p "$BIN_DIR"
chmod +x "$ROOT/bin/aioco" "$ROOT/scripts/"* 2>/dev/null || true
ln -sfn "$ROOT/bin/aioco" "$LINK"

printf 'AI Company OS installed\n'
printf 'Root: %s\n' "$ROOT"
printf 'Command: %s\n' "$LINK"

case ":$PATH:" in
  *":$BIN_DIR:"*)
    printf 'PATH: OK\n'
    ;;
  *)
    printf '\nAdd to PATH:\n'
    printf '  export PATH="%s:$PATH"\n' "$BIN_DIR"
    printf '\nFor bash:\n'
    printf '  echo '\''export PATH="%s:$PATH"'\'' >> ~/.bashrc\n' "$BIN_DIR"
    ;;
esac

printf '\nVerify:\n'
printf '  aioco doctor\n'
printf '\nStart workspace:\n'
printf '  aioco init my-company\n'
printf '  cd my-company\n'
printf '  AI_COMPANY_FAKE_AGENTS=true aioco intake "Decide launch plan" --fake-run\n'
