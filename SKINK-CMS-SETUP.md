# Skinkpedia: visual editor and header fix

## What this package does

1. **Fixes the homepage menu.** The repository builds the menu correctly (checked in a browser here). The live site was not applying the menu stylesheet, so every stylesheet link now carries a version number (`?v=2`) that forces browsers and Cloudflare to fetch the current files.
2. **Adds an editor at `/admin/`** for the 55 articles (title, search description, dates, hero image, structure fields, and the article text).
3. **Makes article dates real and editable.** See "Dates" below.
4. Lets the QA scripts ignore the `/admin/` page so builds keep passing.
5. Adds a `previews` block to `wrangler.jsonc` so Cloudflare branch previews deploy.

## Install (no local copy of the repo needed)

1. Unzip the package.
2. On GitHub open `yes155/skinkpedia` → **Add file → Upload files**.
3. Drag the folders `build`, `content`, `public`, `templates` and the two loose files (`wrangler.jsonc`, `SKINK-CMS-SETUP.md`) into the page. There are about 65 files, under GitHub's 100-file limit per upload.
4. At the bottom choose **Create a new branch**, name it `cms-setup`, and click **Propose changes**, then **Create pull request**.
5. Open the preview for `cms-setup` in Cloudflare (Workers & Pages → skinkpedia → the `cms-setup` preview). Check the homepage menu and one article. If good, **Merge pull request**.

## After merging

- In Cloudflare, Production → Settings → Builds, the build command must be exactly:
  `pip install -r requirements.txt && python build/build.py && python build/qa.py && python build/seo_qa.py`
- On GitHub, set the repo's **Website** field (About → gear icon) to `https://skinkpedia.f-abdullah79.workers.dev` (change it to the real domain when you buy one). The shared login service uses this to know which sites may log in.
- Open `/admin/` on the site and **Login with GitHub**.

## Using the editor

Articles → pick one → edit → Save → set to **Ready** → **Publish**. Each save is a draft pull request; publishing merges it and rebuilds the site.

- Do not change **Page ID** or **URL path** on an existing article. The URL path is the live address.
- The text box opens in plain Markdown, which keeps tables and links exactly as written. The visual mode can reformat tables, so use it only for light edits.
- Set **Last updated** to today when you make a real change.
- **Meta description**: leave empty to auto-generate. If you write one, use 105 to 165 characters (the build fails above 165).
- A **new article** needs: a unique Page ID, a URL path, a Parent page ID, tier, section, template, its own hero image (.webp), and a first paragraph in bold that gives the answer in one or two sentences. It then appears in its parent page, the sitemap and the QA checks automatically. I tested this with a sample article.

## Dates: please review

The 55 articles had **no real dates**. The build invented them from each file's position in the folder (for example, Fire Skink showed "published March 31, 2026, updated August 12, 2026"). Those invented dates were also in the Google structured data. In this package the current dates are written into each article, so the pages are unchanged and the dates no longer shift when an article is added. **You should replace them with the real publish and update dates** in the editor, because search engines expect these dates to be accurate.

## Not in the editor yet

The 9 trust pages (About, Editorial Policy, Privacy and so on), the homepage text and the menu are still in `content/trust/`, `templates/` and `build/`.

## Other things I noticed

- **Domain:** `build/config.py` uses `SITE_URL = https://skinkpedia.online`, so every canonical link, the sitemap and social-sharing tags point at a domain you do not own yet. Change `SITE_URL` the day you buy the real domain.
- **`dist/` in the repo is outdated.** It holds an old build that Cloudflare rebuilds anyway. It can be removed from the repo later.

## Verified

- With the new dates and code, the built site is byte-for-byte identical to the current one (before adding the version numbers and the admin page).
- The site's `qa.py` and `seo_qa.py` pass.
- A new sample article built, appeared in the sitemap and in its hub page.
- Not tested: the editor screen in a browser, and the live menu fix on your Cloudflare site.
