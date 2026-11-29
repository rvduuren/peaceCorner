# Operations handbook

One-time GitHub settings, recommended **release line** hardening, **draft publisher** credentials, and how **production host** fits later. Behaviour matches [ADR-0001](adr/0001-release-line-and-public-preview.md), [ADR-0004](adr/0004-github-pages-deploy-workflow.md), and [ADR-0006](adr/0006-draft-publisher-preview-write.md); vocabulary follows `GLOSSARY.md`.

## Branch roles (quick reference)

| Line | Branch | What runs | What ships |
|------|--------|-----------|------------|
| **Release line** | `main` | Lint + static generate ([`.github/workflows/release-line.yml`](../.github/workflows/release-line.yml)) | Nothing—checks only |
| **Public preview** | `preview` | Docker Compose build + GitHub Pages deploy ([`.github/workflows/preview-line.yml`](../.github/workflows/preview-line.yml)) | [Public preview](https://rvduuren.github.io/peaceCorner/) |

## Enable GitHub Pages (owner, one-time)

The repository cannot flip this switch via checked-in automation; an owner with **Settings** access does it once.

1. Open the repo on GitHub → **Settings** → **Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions** (not “Deploy from a branch”).
3. Save. No further Pages UI configuration is required for the preview workflow—the **Preview line** workflow uploads `.output/public` and calls `actions/deploy-pages`.

After this step, the next push to `preview` should build and publish the **public preview**. Until Pages uses the Actions source, preview deploy jobs may fail even when the workflow is correct.

Concurrent pushes to `preview` cancel older in-progress **Preview line** runs so the live site reflects the latest commit (see ADR-0004).

**Verify:** **Actions** → open a **Preview line** run on a `preview` push → the `deploy` job should finish and **Settings → Pages** should show a recent deployment URL.

## Recommended release line protection (document only)

Peace Corner does **not** apply branch protection or rulesets from this repo. When you want a stricter **release line**, configure them in GitHub (**Settings** → **Branches** → **Branch protection rules** or **Rulesets**) for `main`.

Suggested policy (align with ADR-0001):

- **Require a pull request** before merging (optional for solo maintainers, but keeps review explicit).
- **Require status checks to pass** before merging. Required checks should match the **Release line** workflow:
  - `Release line / quality` (job `quality`: `npm run lint`, then `npm run generate` with production base URL env).
- **Do not require deploy checks on `main`**—there is no Pages deploy on the release line by design.
- Consider disallowing force-pushes and deletions on `main` once history should stay stable.

Status check names appear after at least one successful workflow run on a pull request targeting `main`. If the exact name differs slightly in the UI, pick the check that corresponds to the **Release line** workflow’s `quality` job.

Direct pushes to `preview` remain allowed so humans and the **draft publisher** can refresh the **public preview** without a pull-request gate on that branch.

## Draft publisher credential (preview line only)

The **draft publisher** is automation that commits and pushes to **`preview`** so drafts reach readers after the normal **Preview line** workflow runs. It does **not** call GitHub Pages APIs or replace the deploy workflow.

**Deploy** still uses the workflow’s `GITHUB_TOKEN` (`contents: read`, `pages: write`, `id-token: write`)—no PAT for Pages upload/deploy.

**Publisher pushes** need a separate machine credential, stored only where the automation runs (repository or organization secret), never committed:

1. Create a **fine-grained personal access token** (GitHub → **Settings** → **Developer settings** → **Fine-grained tokens**).
2. **Repository access:** only `rvduuren/peaceCorner` (this repo).
3. **Permissions → Repository permissions → Contents:** **Read and write** (to push commits).
4. Restrict the token to branch **`preview`** when GitHub’s UI allows branch scoping; if not, treat the token as preview-only by convention and only use it to push `preview`.
5. Do **not** grant Administration, Workflows, or other scopes the publisher does not need.
6. Store the token as a secret consumed by the bot or agent (for example `PEACE_CORNER_DRAFT_PUBLISHER_TOKEN`); rotate if leaked.

The publisher’s only job is `git push` (or equivalent) to `preview`. Pages deploy is triggered automatically by that push, same as a human push.

A GitHub App with installation tokens is a possible future upgrade if branch rules or org policy require it (see ADR-0006); it is not required for day one.

## Production host (future, not automated here)

**Production host** means serving the **release line** live from infrastructure you control (for example a VPS), distinct from the GitHub Pages **public preview**.

Today:

- No VPS pipeline, deploy workflow, or production secrets exist on `main`.
- Merging to `main` runs quality checks only; it does **not** update the live site readers see on GitHub Pages.
- Staging for readers stays on the **public preview** until a deliberate production path is designed.

When production hosting is added, record it in a new ADR and extend this handbook (build promotion from `main`, secrets, DNS). Until then, treat ADR-0001 as the source of truth: production automation is intentionally deferred.

## Related docs

- Workflows: [release-line.yml](../.github/workflows/release-line.yml), [preview-line.yml](../.github/workflows/preview-line.yml)
- Local and CI build parity: [ADR-0003](adr/0003-docker-compose-build-and-local-preview.md)
- Base URL and generate output: [ADR-0002](adr/0002-static-site-generate-and-base-url.md)