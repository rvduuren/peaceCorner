# Draft publisher write access to the preview line

Humans and automation may land draft posts by pushing to **`preview`**. The **draft publisher** is automation (for example a Cursor agent or bot) that commits and pushes without going through a pull request on that branch. Deployment still happens only via the existing preview workflow after the push— the publisher does not call Pages APIs directly.

Credential model: a **fine-grained personal access token** (or equivalent machine credential) scoped to this repository with **contents write on branch `preview` only**, stored as a repository or org secret consumed by the automation—not the deploy workflow’s `GITHUB_TOKEN`. Lighter-weight branch protection and rulesets may be added later; day one is documentation plus secret hygiene.

**Considered options**: GitHub App with installation tokens (more moving parts for a solo blog)—deferred unless branch rules or org policy require it.