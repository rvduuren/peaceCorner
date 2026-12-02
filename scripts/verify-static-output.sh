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

blogs_index="${public}/blogs/index.html"
if [[ ! -f "${blogs_index}" ]]; then
  echo "missing ${blogs_index}" >&2
  exit 1
fi

blogs_dir="${public}/blogs"
legacy_markers=(
  'Connect You Namecheap Domain'
  'redis-ttl-jitter'
  'float-make-my-dollar'
  'fix-tailwindcss-intellisense'
  'stackoverflow.com'
  'Create Namespace Subdomain'
)

for forbidden in "${legacy_markers[@]}"; do
  if grep -rqiF --include='*.html' "${forbidden}" "${blogs_dir}"; then
    echo "unexpected legacy post marker (${forbidden}) under ${blogs_dir}" >&2
    exit 1
  fi
done

blogs_body="$(cat "${blogs_index}")"
if ! grep -qF 'Seeking Peace' <<<"${blogs_body}"; then
  echo "expected Seeking Peace in ${blogs_index}" >&2
  exit 1
fi

if ! grep -qF 'Fold of Peace' <<<"${blogs_body}"; then
  echo "expected Fold of Peace introduction in ${blogs_index}" >&2
  exit 1
fi

seeking_story="${blogs_dir}/seeking-peace/index.html"
if [[ ! -f "${seeking_story}" ]]; then
  echo "missing ${seeking_story}" >&2
  exit 1
fi

if ! grep -qF 'seeking_peace' <<<"$(cat "${seeking_story}")"; then
  echo "expected peacecorner.jp attribution link in ${seeking_story}" >&2
  exit 1
fi

story_routes="$(find "${blogs_dir}" -mindepth 2 -maxdepth 2 -name 'index.html' | wc -l)"
if [[ "${story_routes}" -lt 23 ]]; then
  echo "expected at least 23 generated blog story routes, found ${story_routes}" >&2
  exit 1
fi

echo "ok: blogs output matches Fold of Peace migration expectations"

categories_index="${public}/categories/index.html"
if [[ ! -f "${categories_index}" ]]; then
  echo "missing ${categories_index}" >&2
  exit 1
fi

hero_pages=(
  "${index}"
  "${blogs_index}"
  "${categories_index}"
)

for hero_html in "${hero_pages[@]}"; do
  hero_body="$(cat "${hero_html}")"
  if grep -qF 'freepik--' <<<"${hero_body}"; then
    echo "unexpected legacy dog SVG (freepik) in ${hero_html}" >&2
    exit 1
  fi
  if ! grep -qE '/peaceCorner/blogs/|href="/blogs/' <<<"${hero_body}"; then
    echo "expected hero teaser link into blogs in ${hero_html}" >&2
    exit 1
  fi
  if ! grep -qiE '<img[^>]+|/_ipx/|blogs-img/' <<<"${hero_body}"; then
    echo "expected hero teaser image in ${hero_html}" >&2
    exit 1
  fi
done

echo "ok: hero teasers present on home, blogs, and categories index pages"

home_hero_link="$(grep -oE 'href="[^"]*blogs/[^"]*"' "${index}" | head -n 1 || true)"
blogs_hero_link="$(grep -oE 'href="[^"]*blogs/[^"]*"' "${blogs_index}" | head -n 1 || true)"
categories_hero_link="$(grep -oE 'href="[^"]*blogs/[^"]*"' "${categories_index}" | head -n 1 || true)"

if [[ -n "${home_hero_link}" && -n "${blogs_hero_link}" && -n "${categories_hero_link}" ]]; then
  if [[ "${home_hero_link}" == "${blogs_hero_link}" && "${blogs_hero_link}" == "${categories_hero_link}" ]]; then
    echo "expected independent hero seeds (three pages should not all link to the same post when pool has multiple posts)" >&2
    exit 1
  fi
fi

echo "ok: hero teaser seeds differ across list-page heroes"