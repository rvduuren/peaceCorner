# Peace Corner

A personal blog and quiet corner on the web: prose and posts published first to a static staging site, with a separate release line reserved for future production hosting.

## Language

**Peace Corner**:
The blog and its editorial identity—the name readers see in titles and metadata.
_Avoid_: peaceCorner (as a proper noun in user-facing copy), Nuxt Blog

**Post**:
A single piece of published writing, usually authored as markdown under the blog’s content collection.
_Avoid_: Article, entry, blog item

**Release line**:
The branch and quality bar that represent “ready for production”; today it runs automated checks only, with live production hosting planned later.
_Avoid_: main (when speaking to non-developers), production branch

**Public preview**:
The always-on static staging site readers can visit before production exists; updates land when the preview line receives new commits.
_Avoid_: staging URL, GitHub Pages (as the concept name), preview environment

**Draft publisher**:
Automation (bot or agent) that may commit and push draft work directly to the preview line so the public preview updates without human git steps.
_Avoid_: deploy bot, CI bot (deploy is a separate step triggered by that push)

**Production host**:
The future always-on server that will serve the release line live; not wired in the repository yet.
_Avoid_: VPS (in glossary prose—fine in technical docs), live server