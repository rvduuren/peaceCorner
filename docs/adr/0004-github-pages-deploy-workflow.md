# GitHub Pages deploy on preview pushes only

Deployment is tied to **public preview**, not the release line. A workflow on push to `preview` builds via Docker Compose, uploads `.output/public` as a Pages artifact, and deploys with the official GitHub Actions. Workflow permissions are minimal: `contents: read`, `pages: write`, `id-token: write` on the default `GITHUB_TOKEN`. No personal access token is stored for deploy; no approval gate on the `github-pages` environment for solo use.

Concurrent pushes use **cancel-in-progress** concurrency so the latest preview wins. Repository **Settings → Pages → Build and deployment → GitHub Actions** must be enabled once manually (not automatable without admin APIs).

Upstream template workflows under `.github/workflows/` are replaced by Peace Corner workflows; we do not run nurRiyad’s `build.yml` against this deployment model.