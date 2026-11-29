# Docker Compose for reproducible static builds

Static builds for Pages should not depend on whatever Node version happens to be on a laptop. A Compose service runs **`nuxt generate`** inside **Node 22 bookworm-slim**, mounting the repo and emitting `.output/public` on the host. GitHub Actions on the preview line should invoke the same Compose build so “works in CI” matches “works in Docker.”

A second, lightweight **nginx** (or equivalent) service serves the generated directory locally for smoke tests after a build. Compose is not required for day-to-day authoring (`nuxt dev` remains the normal edit loop); it exists for **build parity** and optional static preview.

The upstream template ships **npm** (`package-lock.json`); the container and CI use `npm ci` unless we deliberately migrate package managers later.