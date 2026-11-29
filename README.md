# Peace Corner

A personal blog and quiet corner on the web: Nuxt 4, Nuxt Content, and Tailwind, built for static generation and GitHub Pages at `/peaceCorner/`.

## Development

```bash
npm ci
cp .env.example .env   # optional; defaults work for local dev at /
npm run dev
```

## Production-style static build

```bash
export NUXT_APP_BASE_URL=/peaceCorner/
export NUXT_PUBLIC_SITE_URL=https://rvduuren.github.io/peaceCorner
npm run generate
```

Publishable output is under `.output/public`.

## Project docs

- `GLOSSARY.md` and `docs/adr/` — domain and architecture decisions
- `docs/attribution.md` — nuxt-blog template credit
- `AGENTS.md` — agent workflow pointers

## Attribution

Layout and tooling were bootstrapped from [nurRiyad/nuxt-blog](https://github.com/nurRiyad/nuxt-blog) (`update-2026`). See `LICENSE` and `docs/attribution.md`.