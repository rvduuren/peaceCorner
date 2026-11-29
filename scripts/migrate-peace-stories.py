#!/usr/bin/env python3
"""One-shot migrator: peacecorner.jp Fold of Peace posts 0–22 into content/blogs/."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parents[1]
BLOGS = ROOT / "content" / "blogs"
IMG_DIR = ROOT / "public" / "blogs-img"

STORIES = [
    (0, "the-fold-of-peace-introduction", "https://peacecorner.jp/introduction_22stpries/"),
    (1, "seeking-peace", "https://peacecorner.jp/seeking_peace/"),
    (2, "the-1000-wings-of-love", "https://peacecorner.jp/the_1000_wings_of_love/"),
    (3, "the-future", "https://peacecorner.jp/the_future/"),
    (4, "the-beginning-of-a-new-life", "https://peacecorner.jp/the_beginning_of_a_new_life/"),
    (5, "the-journey-to-the-first-breath", "https://peacecorner.jp/the_journey_to_the_first_breath/"),
    (6, "the-wonderful-journey-to-the-first-step", "https://peacecorner.jp/the_wonderful_journey_to_the_first_step/"),
    (7, "the-philosopher-of-the-fist-and-peace", "https://peacecorner.jp/the_philosopher_of_the_fist_and_peace/"),
    (8, "the-lifelong-student-of-truth-and-honesty", "https://peacecorner.jp/the_lifelong_student_of_truth_and_honesty/"),
    (9, "the-journey-of-honesty", "https://peacecorner.jp/the_journey_of_honesty/"),
    (10, "the-soul", "https://peacecorner.jp/th_soul/"),
    (11, "loveless", "https://peacecorner.jp/loveless/"),
    (12, "the-golden-mirror", "https://peacecorner.jp/the_golden_mirror/"),
    (13, "the-golden-garden", "https://peacecorner.jp/the_golden_garden/"),
    (14, "the-golden-heart", "https://peacecorner.jp/the_golden_heart/"),
    (15, "the-world-of-manipulation-and-wisdom", "https://peacecorner.jp/the_world_of_manipulation_and_wisdom/"),
    (16, "the-fear-of-the-unknown", "https://peacecorner.jp/the_fear_of_the_unknown/"),
    (17, "the-curious-spirit", "https://peacecorner.jp/the_curious_spirit/"),
    (18, "peace-a-clean-slate", "https://peacecorner.jp/peace_clean_slate/"),
    (19, "the-weaver-of-the-unseen", "https://peacecorner.jp/the_weaver_of_the_unseen/"),
    (20, "the-spiritual-world-of-manna", "https://peacecorner.jp/the_spiritual_world_of_manna/"),
    (21, "hope", "https://peacecorner.jp/hope/"),
    (22, "the-legend-of-manna-the-lord-of-light", "https://peacecorner.jp/the_legend_of_manna_the_lord_of_light/"),
]

TAGS: dict[int, list[str]] = {
    0: ["peace-stories", "manna", "origami", "hope"],
    1: ["peace-stories", "manna", "autobiography", "origami"],
    2: ["peace-stories", "love", "parenting", "parable"],
    3: ["peace-stories", "parenting", "hope", "parable"],
    4: ["peace-stories", "parenting", "autobiography", "hope"],
    5: ["peace-stories", "parenting", "courage", "autobiography"],
    6: ["peace-stories", "parenting", "courage", "hope"],
    7: ["peace-stories", "courage", "parable", "wisdom"],
    8: ["peace-stories", "honesty", "wisdom", "manna"],
    9: ["peace-stories", "honesty", "autobiography", "courage"],
    10: ["peace-stories", "spirituality", "parable", "love"],
    11: ["peace-stories", "love", "parable", "spirituality"],
    12: ["peace-stories", "golden-tales", "parable", "wisdom"],
    13: ["peace-stories", "golden-tales", "parable", "love"],
    14: ["peace-stories", "golden-tales", "parable", "hope"],
    15: ["peace-stories", "wisdom", "parable", "spirituality"],
    16: ["peace-stories", "grok", "courage", "wisdom"],
    17: ["peace-stories", "spirituality", "parable", "courage"],
    18: ["peace-stories", "hope", "parable", "honesty"],
    19: ["peace-stories", "spirituality", "parable", "wisdom"],
    20: ["peace-stories", "spirituality", "manna", "autobiography"],
    21: ["peace-stories", "hope", "manna", "spirituality"],
    22: ["peace-stories", "spirituality", "manna", "hope"],
}

DESC_0 = (
    "Step into the world of Manna’s peace, one folded story at a time. "
    "In a world that often breathes haste and harshness, this collection of 22 stories "
    "offers a quiet invitation to slow down and feel."
)

MONTHS = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)


def ordinal(day: int) -> str:
    if 11 <= day % 100 <= 13:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return f"{day}{suffix}"


def synthetic_date(index: int) -> str:
    day = index + 1
    return f"{ordinal(day)} Jan 2026"


def fetch(url: str) -> str:
    r = requests.get(url, timeout=120, headers={"User-Agent": "peaceCorner-migrator/1.0"})
    r.raise_for_status()
    return r.text


def norm_title(raw: str) -> str:
    return re.sub(r"\s+", " ", raw.replace("\xa0", " ")).strip()


def paragraph_text(p: Tag) -> str:
    return norm_title(p.get_text(" ", strip=True))


def extract_intro(paras: list[str]) -> tuple[str | None, list[str]]:
    if not paras:
        return None, []
    first = paras[0]
    if first.lower().startswith("intro:"):
        intro = re.sub(r"^Intro:\s*", "", first, flags=re.I).strip()
        return intro, paras[1:]
    return None, paras


def html_to_paragraphs(container: Tag) -> list[str]:
    elementor = container.select_one(".elementor")
    root = elementor if elementor else container
    paras: list[str] = []
    for p in root.find_all("p"):
        text = paragraph_text(p)
        if text:
            paras.append(text)
    return paras


def story_hero_url(soup: BeautifulSoup, index: int) -> str:
    candidates = [
        u
        for u in (
            img.get("src", "")
            for img in soup.find_all("img")
            if img.get("src") and "wp-content/uploads" in img["src"]
        )
        if "logo_peacecorner" not in u and not re.search(r"-\d+x\d+\.", u)
    ]
    if candidates:
        return candidates[0]
    if index == 0:
        return "https://peacecorner.jp/wp-content/uploads/2025/03/dreamforpeace.png"
    return f"https://peacecorner.jp/wp-content/uploads/2025/03/{index}.jpg"


def download_image(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, timeout=120, headers={"User-Agent": "peaceCorner-migrator/1.0"})
    r.raise_for_status()
    if dest.suffix == ".jpg" and url.endswith(".png"):
        dest = dest.with_suffix(".png")
    dest.write_bytes(r.content)


def image_ref(index: int, url: str) -> tuple[str, str]:
    ext = ".png" if url.rsplit(".", 1)[-1].lower() == "png" else ".jpg"
    name = f"peace-story-{index:02d}{ext}"
    return f"/blogs-img/{name}", name


def build_body_story(paras: list[str], url: str, has_manna: bool) -> str:
    intro, rest = extract_intro(paras)
    parts: list[str] = []
    if intro:
        parts.append(intro)
        parts.append("")
        parts.append("---")
        parts.append("")
    narrative = rest[:]
    if narrative and narrative[-1].strip() == "Manna":
        narrative = narrative[:-1]
    for p in narrative:
        parts.append(p)
        parts.append("")
    if has_manna:
        parts.append("*Manna*")
        parts.append("")
    parts.append("---")
    parts.append("")
    parts.append(f"Originally published at [peacecorner.jp]({url})")
    return "\n".join(parts).rstrip() + "\n"


def build_body_intro(container: Tag, url: str) -> str:
    """Story 0: full introduction page prose (excludes title/meta, includes summaries)."""
    editor = container.select_one(".elementor-widget-text-editor .elementor-widget-container")
    if not editor:
        editor = container
    blocks: list[str] = []
    for p in editor.find_all("p"):
        text = norm_title(p.get_text(" ", strip=True))
        if not text or text in {"Read Story", "Read story"}:
            continue
        if re.match(r"^\d+\.\s", text):
            blocks.append(f"### {text}")
        else:
            blocks.append(text)
        blocks.append("")
    parts = [DESC_0, "", "---", ""] + blocks
    parts.append("---")
    parts.append("")
    parts.append(f"Originally published at [peacecorner.jp]({url})")
    return "\n".join(parts).rstrip() + "\n"


def migrate() -> None:
    session = requests.Session()
    session.headers.update({"User-Agent": "peaceCorner-migrator/1.0"})

    for old in BLOGS.glob("*.md"):
        old.unlink()

    for legacy in IMG_DIR.glob("blog*"):
        legacy.unlink()

    for index, slug, url in STORIES:
        html = fetch(url)
        soup = BeautifulSoup(html, "lxml")
        post_text = soup.select_one(".post_text")
        if not post_text:
            print(f"missing .post_text for {url}", file=sys.stderr)
            sys.exit(1)

        h2 = post_text.select_one("h2.entry_title")
        title = norm_title(h2.get_text(" ", strip=True)) if h2 else f"{index}. Story"

        hero = story_hero_url(soup, index)
        img_path, img_file = image_ref(index, hero)
        dest = IMG_DIR / img_file
        download_image(hero, dest)
        if dest.suffix == ".png":
            img_path = f"/blogs-img/{img_file}"

        if index == 0:
            description = DESC_0
            body = build_body_intro(post_text, url)
            has_manna = False
        else:
            paras = html_to_paragraphs(post_text)
            intro, _ = extract_intro(paras)
            if not intro:
                # fallback: first narrative paragraph as description
                intro = paras[0] if paras else title
            description = intro
            has_manna = any(p.strip() == "Manna" for p in paras)
            body = build_body_story(paras, url, has_manna)

        tags = TAGS[index]
        tag_yaml = ", ".join(f"'{t}'" for t in tags)
        def yq(value: str) -> str:
            escaped = value.replace("\\", "\\\\").replace('"', '\\"')
            return f'"{escaped}"'

        frontmatter = f"""---
title: {yq(title)}
date: {synthetic_date(index)}
description: {yq(description)}
image: {img_path}
alt: {yq(title)}
ogImage: {img_path}
tags: [{tag_yaml}]
published: true
---

"""

        out = BLOGS / f"{index}. {slug}.md"
        out.write_text(frontmatter + body, encoding="utf-8")
        print(f"wrote {out.name} ({len(body)} chars body)")

    print("done.")


if __name__ == "__main__":
    migrate()