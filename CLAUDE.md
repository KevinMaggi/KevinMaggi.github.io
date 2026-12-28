# CLAUDE.md

Personal website of Kevin Maggi, used mainly as a CV: a static Jekyll site with the Minimal Mistakes theme (a gem), installable as a PWA, deployed to GitHub Pages by `.github/workflows/jekyll.yml`. **Every push to `main` publishes the site.**

## Rules

- **Clean, concise and formal**, while still comprehensive. Follow this when adding or designing something: no slang, emoticons or playful effects, and no decoration that does not help the reader.
- **Don't change existing wording or style unless asked.** The rule above is guidance for new work, not a reason to rewrite what is there.
- **No breaking changes to style or layout.** Compare before and after, at desktop and phone width (375px). If an improvement needs a large visible change, propose it first.
- **Keep accessibility as good as possible.**
- **Keep it a fast, installable PWA that works offline.**
- **SEO matters:** the site should be found by searching the name. Every change keeps the points in the SEO section.
- **Override theme files only when strictly necessary.** Always prefer a non-overriding solution: a setting in `_config.yml`, the `_includes/head/custom.html` hook, or a separate stylesheet or script.
- **Keep frameworks, libraries and tools up to date:** when a newer version is available, move to it, preferring the LTS release where there is one.
- **Never use a `latest` tag:** write the exact version.

## Commands

```bash
bundle exec jekyll serve                        # http://localhost:4000
JEKYLL_ENV=production bundle exec jekyll build  # what CI runs
```

Restart `serve` after editing `_config.yml`. Builds print no warnings: keep it so. Fix them in our files; only the theme's Sass deprecations are silenced (`sass` in `_config.yml`), to be removed once the theme no longer needs it. There are no tests: build, then check in a browser.

## Layout

- `index.html`, `_pages/` (CV, Works, Quotations): page templates, mostly Liquid over `_data/`.
- `_data/*.yml`: the content. Most files document their fields in a comment at the top.
- `assets/css/main.scss` imports the theme, then the partials next to it.
- `assets/{publications,slides,theses,playbills}`: PDFs, referenced from data by file name without `.pdf`.
- `assets/interactives/`: a large exported bundle. Don't edit it or precache it.
- `assets/images/quotations/*.svg`: portraits of the quoted authors, drawn by `tools/portraits/people.py` (not published). Edit the script, not the SVGs.

## Content conventions

- Lists are newest first: the home page shows entry `[0]` of `titles`, `jobs` and `publications`.
- `key` is the page anchor and the target of cross-links. Don't rename one without updating its references.
- A `jobs.yml` entry with `link:` mirrors an entry of another data file.
- The h-index and Erdős number are written by hand in `_pages/works.html`.

## Versions

- Where versions live: `Gemfile` and `Gemfile.lock` (commit both), the CDN addresses in `_config.yml`, the runner, actions and `ruby-version` in the workflow, and `.ruby-version` (same Ruby version in both).
- Keep the `Gemfile` entries whose comment says they prevent errors or warnings, even those for other platforms: update them, don't remove them.
- Pin actions to a full release and runners to an LTS image.
- Before changing the runner or Ruby, check that `ruby/setup-ruby` has that Ruby prebuilt for that runner.

## Theme overrides

Theme files are currently replaced by `_includes/head.html`, `_layouts/single.html` and `_includes/{masthead,author-profile,breadcrumbs}.html`. Remove an override once the theme or a non-overriding solution covers it.

A local copy silently hides upstream changes. After upgrading the theme, three-way merge each override (`git merge-file <ours> <old theme file> <new theme file>`) and read the conflicts: `--ours` drops upstream fixes. Then check `a11y.js`, which depends on the theme's class names, and the file list in `sw.js`.

## Accessibility

- Accessibility fixes go in `assets/js/a11y.js` and `assets/css/a11y.scss`.
- Decorative icons get `aria-hidden="true"`. Icon-only links and buttons get an accessible name.
- Everything works from the keyboard, with visible focus. Nothing is reachable only by hover.
- Keep HTML valid (only `<li>` inside lists), one `h1` per page, one `main` landmark.
- Keep WCAG AA contrast and respect `prefers-reduced-motion`. Don't block text selection or lock screen orientation.

## SEO

- Every indexed page has its own `title` and `description` (front matter; about 50 to 160 characters). The `description` is for search engines, the `excerpt` is what the page shows.
- Share preview: `header.og_image`, a 1200×630 JPEG in `assets/images/social/` (some networks don't show WebP; `head/custom.html` states that size), described by `header.og_image_alt`.
- `robots.txt` is ours. The deploy workflow dates the PDFs by their last commit, for the sitemap's `lastmod`.
- A page that must not be indexed has `robots: noindex` and `sitemap: false`.
- Structured data of the home page: `_includes/structured-data.html`, built from `_data/`. Profile links come from `author.links` and `profiles` in `_config.yml`. The theme also prints a short `Person` block (name and address); leave `social` unset so it doesn't repeat the profiles.
- Internal links use the final address (`/cv/`, with the slash), external ones include `https://`. Check for broken links.
- `assets/interactives/` stays out of the sitemap.

## PWA and performance

- `sw.js`: pages, CSS and JS are network first; CDN files and URLs with `?v=` are cache first (their address changes with their content); images are served from cache and refreshed. PDFs and `assets/interactives/` are never cached.
- Every file in the `PAGES` and `ASSETS` lists must exist: one 404 stops the new service worker from installing.
- A new page goes in `PAGES`, and if it belongs in the menus, in `_data/navigation.yml`, `offline.html` and the `site.webmanifest` shortcuts.
- CDN addresses are set in `_config.yml`. `bootstrap_css` needs its `integrity` hash in `head/custom.html` updated with it.
- A new header image needs a phone version: `cwebp -q 72 -resize 960 0 name.webp -o name-960.webp`.
- A page that uses Academicons (`ai` icons) needs `academicons: true` in its front matter.
- Only Bootstrap's CSS is loaded, not its JavaScript.

## Testing

- A production build uses the real site URL. For local testing add a second config file that sets `url` to the local address.
- The service worker also registers on localhost. Unregister it and clear its caches after testing.
