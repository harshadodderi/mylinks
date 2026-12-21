# mylinks

A personal index of free tools, media and software, sorted by what you want to do.

**Live site: <https://harshadodderi.github.io/mylinks/>**

> **Not affiliated with FMHY** or with any site listed. This page hosts no files; it only links
> to third-party sites. Read the [Disclaimer](#disclaimer) before using it.

## Where the links come from

Every link on this page is scraped from **[FMHY](https://fmhy.net/)** (fmhy.net), using the
lists in its public source repository, [fmhy/edit](https://github.com/fmhy/edit). FMHY's
GitHub organization, with all its projects, is at [github.com/fmhy](https://github.com/fmhy).
The page reads those lists live each time it opens, so it stays in step with FMHY.
All credit for finding and curating the links goes to the FMHY team and contributors.

## FMHY mirrors

If fmhy.net is down or blocked, these copies carry the same lists. All of them were
working when checked on 12 December 2026. The full, current list is at
[fmhy.net/other/backups](https://fmhy.net/other/backups), and the page's **FMHY mirrors**
section loads it live.

**Official**

- [fmhy.net](https://fmhy.net/): main website
- [fmhyclone.pages.dev](https://fmhyclone.pages.dev/)
- [fmhy.pages.dev](https://fmhy.pages.dev/)
- [github.com/fmhy/edit](https://github.com/fmhy/edit): source of the lists

**Backup instances**

- [x.fmhy.bid](https://x.fmhy.bid/) (FMHY X, a different style)
- [retrofmhy.pages.dev](https://retrofmhy.pages.dev/) (Retro FMHY, a different style)
- [fmhy.samidy.com](https://fmhy.samidy.com/)
- [fmhy.jbugel.xyz](https://fmhy.jbugel.xyz/)
- [fmhy.hoffnungfuerdiezukunft.net](https://fmhy.hoffnungfuerdiezukunft.net/)
- [fmhy.ou0.cc](https://fmhy.ou0.cc/)
- [fmhy.jvbf.dev](https://fmhy.jvbf.dev/)
- [a-fmhy.pages.dev](https://a-fmhy.pages.dev/)
- [fmhy.artistgrid.cx](https://fmhy.artistgrid.cx/), also at
  [fmhy.flax.rip](https://fmhy.flax.rip/),
  [fmhy.axinstagram.com](https://fmhy.axinstagram.com/),
  [fmhy.axintsagram.com](https://fmhy.axintsagram.com/) and
  [fmhy.axinstagram.world](https://fmhy.axinstagram.world/)

**Safe for work (no NSFW page)**

- [fmhy.vencat.dev](https://fmhy.vencat.dev/)
- [fmhy.xyz](https://fmhy.xyz/)

**Other backups**

- [Reddit wiki](https://www.reddit.com/r/FREEMEDIAHECKYEAH/wiki/index)
- [GitHub wiki](https://github.com/fmhy/FMHY/wiki)
- [Rentry](https://rentry.org/FMHY)

## What this page adds

- **New** tab: links FMHY added in the last 45 days, plus anything new since your last visit.
- **Streaming hub** at the top of Streaming: FMHY's best-rated picks, a map of every
  streaming section (tile size = links, colour = share starred) and quick jumps to each one.
- **Sites to avoid**: FMHY's list of fake and malware sites, shown as names only.
- **FMHY mirrors**: backup copies of FMHY.
- **Dead links hidden**: links that failed two checks in a row are left out.
- Search, pins, a map of every link, and light and dark themes.

## Run it locally

The page needs to be served over http (browsers block its live lists when it is opened
straight from disk). From this folder:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then open <http://127.0.0.1:8765/>. Press Ctrl+C in the terminal to stop it.

## Keeping it up to date

```bash
python3 tools/refresh.py
```

This checks every link for dead ones and collects FMHY's recent additions, then updates
`index.html`. It needs Python 3.9+, `curl` and `git`, and takes about 20–40 minutes.
A GitHub Action (`.github/workflows/refresh.yml`) runs it every Monday.

## Disclaimer

The same notice is on the page itself, at `#/legal` (linked from every page's footer).

**Not affiliated.** This is an unofficial, independent page. It is not affiliated with, endorsed
by or connected to FMHY (fmhy.net) or to any website, app or service it links to. All product
and site names belong to their owners.

**No files hosted.** This page and this repository host, upload, store and stream no files: no
video, music, software, books or other copyrighted material. They contain only hyperlinks. The
lists of links are read live, in the visitor's browser, from FMHY's public repository
([github.com/fmhy/edit](https://github.com/fmhy/edit)). This page does not control, check,
monitor or vouch for the content of any linked site.

**No endorsement.** A link is not a recommendation, and not a statement that a site is legal,
licensed, safe or still run by the same people. Linked sites may change at any time, and some
may carry malware, scams or material that infringes copyright. Stars and "top picks" reflect
FMHY's own ratings, not a judgement by this page.

**Your responsibility.** You are solely responsible for which sites you visit and for what you
watch, download or install, and for complying with the laws of your country and the terms of
every service you use. Copyright law differs between countries; if you are unsure whether
something is legal where you live, do not use it.

**No warranty, no liability.** This page and its code are provided "as is" and "as available",
for information only, without warranty of any kind, express or implied, including accuracy,
availability or fitness for a purpose. To the fullest extent permitted by law, the maintainer is
not liable for any loss, damage, claim or legal consequence arising from the use of this page or
of any linked site.

**Privacy.** No accounts, cookies, analytics or tracking. Pins, settings and "new since last
visit" data stay in the visitor's own browser storage. The page asks search engines not to
index it (`noindex`), and links open with no referrer.

**Removal requests.** If you own the rights to something a linked site offers, or you run a
listed site and want it gone from this page, [open an issue](../../issues) with the exact link.
It will be hidden from this page promptly, in good faith, with no need for proof of the claim
(it goes in the `REMOVED` list in `index.html`, which the weekly refresh never overwrites). To
have a link removed from the underlying list as well, contact FMHY. GitHub's
[DMCA takedown policy](https://docs.github.com/site-policy/content-removal-policies/dmca-takedown-policy)
also applies to this repository.

**Changes.** This notice may change at any time. Continued use of the page means you accept the
version shown here.
