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

## Visit cards

Four cards show contacts that must not be public, and `/private/` holds the links to them. The site is static and the repository public, so **the encryption alone protects the contacts**: the page addresses are no secret.

### Parts

- `tools/cards/encrypt.rb`: encrypts the `CARD_*` variables into `_data/cards.json` (gitignored). Ruby standard library only: the workflow runs it without Bundler.
- `.github/workflows/jekyll.yml`: step "Encrypt the visit cards", before the build. Only that step receives the secrets.
- `_includes/card.html`: markup and script of a card, included by `_pages/card-{general,detailed,social,full}.html` (at `/card/<version>/`).
- `_pages/private.html` (`/private/`): passphrase form and links to the cards.
- `_layouts/plain.html` (no menu bar, banner, footer or theme scripts) and `assets/css/cards.scss`.
- `sw.js`: on update, saves again the card and private pages already on the device.

### How it works

- A card link is `/card/<version>/#<key>`. The key is 16 random bytes as 22 base64url characters. Browsers don't send what follows `#` to the server.
- A card's data is base64 of IV (12 bytes), ciphertext and tag (16), AES-128-GCM, one key per card. In clear it is JSON with `email`, `phone`, `telegram`, `facebook`, `twitter`, `instagram`, as far as the card has them.
- The data of `/private/` (`hub`) is base64 of salt (16 bytes), IV, ciphertext and tag, AES-256-GCM. The key is derived from the passphrase (NFC, surrounding spaces removed) by PBKDF2-HMAC-SHA256 with 600,000 iterations. In clear it is the four card keys and `unset`, the names of the contacts with no value, whose icons `/private/` leaves out.
- No passphrase or hash is stored: a wrong key makes decryption fail. IVs and salt are new at every build.

### What each card shows

Name, photograph, current job, website and LinkedIn are on every card, in clear. The other contacts are shown only if their secret is set; a card with none has no "Get in touch" box.

| | general | detailed | social | full |
|---|---|---|---|---|
| Email | yes | yes | yes | yes |
| Phone | | yes | | yes |
| WhatsApp (from the phone) and Telegram | | | | yes |
| Facebook, X and Instagram | | | yes | yes |
| Table official role | | | yes | yes |

General and detailed are work cards. Social and full are general purpose, with a neutral share preview instead of a work picture.

The cards read the first entry of `jobs.yml`, the role without `to` of `basketball_refereeing` in `sport.yml`, the `LinkedIn` entry of `author.links` and `author.name` (first and last word, for the saved contact). Check them after changing any of these.

### Rules

- Never commit or print a contact, key or passphrase. Messages of `encrypt.rb` name variables only.
- **The workflow logs are public.** GitHub masks only the exact text of a secret, so a value that is reformatted, split or decoded would show: add no output of values, no `set -x` and no dump of the environment. Masking also gives away a secret equal to text the log shows anyway (a user name equal to the repository owner's, for instance).
- Facebook, X and Instagram come only from secrets: never name those accounts in the repository.
- A card's data holds only what that card shows: whoever has the link can read all of it, whatever the page displays.
- Private values go only into the encrypted data, never into markup, Liquid, front matter or `_data/*.yml`.
- The key stays after `#`: never in the path or query.
- Never put a third-party script on these pages: it could read the key in the address. `_includes/head.html`, `head/custom.html` and `head_scripts` apply to them too, so wrap any new script there (analytics, for instance) in `unless page.layout == "plain"`.
- Card and private page scripts stay inline, so that a saved page works offline.
- Every encryption uses a random IV.
- The pages keep `robots: noindex`, `sitemap: false` and `search: false`, and stay out of the menus, `robots.txt` and the `sw.js` lists.
- `a11y.js` is not loaded on them: their accessibility is in their own markup and `cards.scss`.

### Changing them

- What a card shows: change together the data in `encrypt.rb`, the markup, script and saved contact in `card.html`, the `shown` lists and icons in `private.html`, and the table above.
- A new secret: add it to `SAMPLE` (and to `REQUIRED` if mandatory) and to the `env` of the workflow step. Without the latter it is silently missing from the published card.
- Encryption: change `encrypt.rb` and the scripts together. The number of iterations is written in both `encrypt.rb` and `private.html`.
- File names and addresses: `private.html` finds the cards as `card-<version>.html`, and `sw.js` recognises the pages by `/card/` and `/private/` in the path.
- A new card address or key breaks the links already shared. New contacts or a new passphrase don't.

### Secrets

- Required: `CARD_KEY` (general), `CARD_DETAILED_KEY`, `CARD_SOCIAL_KEY`, `CARD_FULL_KEY` and `CARD_PASSPHRASE` (at least 20 characters, chosen at random).
- Optional: `CARD_EMAIL`, `CARD_PHONE` (`+`, digits and spaces), `CARD_TELEGRAM`, `CARD_FACEBOOK`, `CARD_TWITTER`, `CARD_INSTAGRAM` (the last four are user names).
- The four keys differ, each from `ruby -rsecurerandom -e 'puts SecureRandom.urlsafe_base64(16)'`. The sample values in `encrypt.rb` are public: never use them.
- With no required secret, email or phone set, the pages are published empty. Otherwise a missing required secret fails the whole deployment.
- A changed secret takes effect when the workflow runs again.

### Limits

- A link gives access to its card, the passphrase to all four.
- The encrypted data is public, so the passphrase can be guessed offline: its randomness is the protection.
- To revoke a link, change its key; old copies of the page and saved contacts remain. If the passphrase may be known, change it and all four keys.

### Checking a change

```bash
ruby tools/cards/encrypt.rb --sample    # made-up values; replaces _data/cards.json
bundle exec jekyll serve
```

- `localhost:4000/private/` opens without a passphrase (development builds only). `127.0.0.1:4000/private/` asks for it: `sample passphrase for development`.
- Open each card from there: it shows exactly its column of the table. A wrong key shows an error.
- A production build has no "Unlocked for development" and no `/card/` or `/private/` page in `sitemap.xml` or `lunr-store.js`.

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
- A new page goes in `PAGES`, and if it belongs in the menus, in `_data/navigation.yml`, `offline.html` and the `site.webmanifest` shortcuts. The visit card pages are the exception.
- CDN addresses are set in `_config.yml`. `bootstrap_css` needs its `integrity` hash in `head/custom.html` updated with it.
- A new header image needs a phone version: `cwebp -q 72 -resize 960 0 name.webp -o name-960.webp`.
- A page that uses Academicons (`ai` icons) needs `academicons: true` in its front matter.
- Only Bootstrap's CSS is loaded, not its JavaScript.

## Testing

- A production build uses the real site URL. For local testing add a second config file that sets `url` to the local address.
- The service worker also registers on localhost. Unregister it and clear its caches after testing.
