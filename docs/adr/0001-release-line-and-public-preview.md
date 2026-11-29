# Release line vs public preview branches

Peace Corner separates **what must stay clean** from **what should ship to readers quickly**. The **release line** (`main`) is the default branch: lint and a full static generation run on every push and on pull requests targeting it, with no deployment attached. The **public preview** line (`preview`) is the long-lived branch whose pushes build and deploy the static site to GitHub Pages at the project URL. Initially `preview` matches `main` after import so staging is verifiable immediately.

**Production host** automation for the release line is intentionally out of scope for now; an ADR or follow-up doc will describe VPS deployment when it exists. Direct pushes to `preview` are allowed so humans and the **draft publisher** can publish without a pull-request gate; the release line remains the place for reviewed, check-gated changes.

Branch protection on `main` (required status checks, no force-push) is **documented** here and in setup notes, not applied via automation in the repo—the repository owner enables rules in GitHub when ready.