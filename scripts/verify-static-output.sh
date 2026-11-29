#!/usr/bin/env bash
# Primary verification seam (issue #1): production-style generate wrote HTML with /peaceCorner/ assets.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
public="${root}/.output/public"
index="${public}/index.html"

if [[ ! -f "${index}" ]]; then
  echo "missing ${index} (run npm run generate or: docker compose run --rm build)" >&2
  exit 1
fi

if [[ ! -s "${index}" ]]; then
  echo "empty ${index}" >&2
  exit 1
fi

if ! grep -q '/peaceCorner/' "${index}"; then
  echo "expected /peaceCorner/ asset references in ${index}" >&2
  exit 1
fi

echo "ok: ${index} references /peaceCorner/ assets"