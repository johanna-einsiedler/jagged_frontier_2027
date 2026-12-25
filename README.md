# jagged_frontier_2027

Course material for the GRACE course (January 2027): the source of the participants' website and the templates they download.

## Layout

| Path | What it is |
| --- | --- |
| `docs/` | Website pages in Markdown. GitHub Pages turns them into HTML (Jekyll). Start with `docs/walkthrough.md`. |
| `templates/project-management/` | The template folder participants download. |

## Editing

Edit the Markdown in `docs/` directly. Steps still marked `TODO` haven't been tested in the run-through yet. Notes from the run-through go in the table at the bottom of `walkthrough.md`.

## Preview

- **On github.com:** open any `.md` file in the repo to see it rendered.
- **As a website:** Settings → Pages → Source "Deploy from a branch" → branch `main`, folder `/docs` → Save. After about a minute the site is at `https://johanna-einsiedler.github.io/jagged_frontier_2027/`.

## Password protection (not set up yet)

Plan: a GitHub Action builds the pages, zips the template, encrypts the HTML with [StatiCrypt](https://github.com/robinmoisson/staticrypt) (one shared password) and deploys to Pages. Open points:

- **A public repo makes the password pointless:** anyone can read the Markdown here. Either keep this repo private (Pages from a private repo needs a paid GitHub plan), or publish from a second repo that holds only the built, encrypted site.
- **StatiCrypt protects HTML pages only.** A zip can be fetched by anyone who has its URL. That's fine for empty templates.
