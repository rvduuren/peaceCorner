# Static site via `nuxt generate` and project-site base URL

GitHub Pages for this repository is a **project site**, not a user root site. The canonical public URL is `https://rvduuren.github.io/peaceCorner/`, and generated assets must assume the path prefix `/peaceCorner/`. All environments that produce the Pages artifact (CI, Docker Compose build, and the preview deploy workflow) set that prefix through environment configuration; local development may override via env (for example serving at `/` during authoring) as documented in `.env.example`.

The single authoritative static build command is **`nuxt generate`**, with publishable output under **`.output/public`**. We did not choose server-side hosting on Pages or a `gh-pages` branch push—official **`upload-pages-artifact`** and **`deploy-pages`** consume that directory from Actions runs triggered only on the preview line.

**Considered options**: `nuxt build` with prerender-only Nitro output (template default lean)—rejected for CI clarity in favor of one obvious `generate` step and one output path.