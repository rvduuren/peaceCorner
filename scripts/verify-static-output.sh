#!/usr/bin/env bash
# Primary verification seam (issue #1, #11): production-style generate wrote expected static HTML.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
public="${root}/.output/public"
index="${public}/index.html"
about="${public}/about/index.html"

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

if [[ ! -f "${about}" ]]; then
  echo "missing ${about}" >&2
  exit 1
fi

about_body="$(cat "${about}")"

if ! grep -qF 'What is the Peace Corner?' <<<"${about_body}"; then
  echo "expected chapter title in ${about}" >&2
  exit 1
fi

if ! grep -qF 'everyone who longs for peace' <<<"${about_body}"; then
  echo "expected chapter body text in ${about}" >&2
  exit 1
fi

if ! grep -qE '/peaceCorner/about/dsc01037|about/dsc01037\.jpg' <<<"${about_body}"; then
  echo "expected vendored about image path in ${about}" >&2
  exit 1
fi

for forbidden in 'riyad.jpg' 'stack-overflow' 'Dive into web development' 'stackoverflow.com'; do
  if grep -qiF "${forbidden}" <<<"${about_body}"; then
    echo "unexpected legacy About marker (${forbidden}) in ${about}" >&2
    exit 1
  fi
done

echo "ok: ${about} matches Peace Corner chapter expectations"