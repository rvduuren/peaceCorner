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

## Docker Compose (reproducible build)

Same production env vars as above, pinned Node 22 (`docs/adr/0003-docker-compose-build-and-local-preview.md`):

```bash
docker compose run --rm build
npm run verify:static
```

If a host `npm run generate` fails with permission errors on `.output/` after Compose wrote that tree, remove `.output` or fix ownership (`chown -R "$(id -un)":"$(id -gn)" .output`) before running generate on the host again.

Optional local smoke server (GitHub Pages path `/peaceCorner/`; not the same as `npm run preview`):

```bash
docker compose --profile preview up
# open http://localhost:8080/peaceCorner/
```

## Project docs

- `GLOSSARY.md` and `docs/adr/` — domain and architecture decisions
- `docs/operations.md` — GitHub Pages setup, branch protection, draft publisher, production host (future)
- `docs/attribution.md` — nuxt-blog template credit
- `AGENTS.md` — agent workflow pointers

## Attribution

Layout and tooling were bootstrapped from [nurRiyad/nuxt-blog](https://github.com/nurRiyad/nuxt-blog) (`update-2026`). See `LICENSE` and `docs/attribution.md`.