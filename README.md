# mylinks

A personal index of free tools, media and software, sorted by what you want to do.

## Where the links come from

Every link on this page is scraped from **[FMHY](https://fmhy.net/)** (fmhy.net), using the
lists in its public source repository, [fmhy/edit](https://github.com/fmhy/edit).
The page reads those lists live each time it opens, so it stays in step with FMHY.
All credit for finding and curating the links goes to the FMHY team and contributors.

## What this page adds

- **New** tab: links FMHY added in the last 45 days, plus anything new since your last visit.
- **Sites to avoid**: FMHY's list of fake and malware sites, shown as names only.
- **FMHY mirrors**: backup copies of FMHY.
- **Dead links hidden**: links that failed two checks in a row are left out.
- Search, pins, a map of every link, and light and dark themes.

## Keeping it up to date

```bash
python3 tools/refresh.py
```

This checks every link for dead ones and collects FMHY's recent additions, then updates
`index.html`. It needs Python 3.9+, `curl` and `git`, and takes about 20–40 minutes.
A GitHub Action (`.github/workflows/refresh.yml`) runs it every Monday.
