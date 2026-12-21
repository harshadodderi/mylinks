# mylinks

A personal index of free tools, media and software, sorted by what you want to do.

**Live site: <https://harshadodderi.github.io/mylinks/>**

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
