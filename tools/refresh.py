#!/usr/bin/env python3
"""Refresh the data block in index.html.

  * DEAD_LIST: links in the FMHY lists that are gone. Every link is fetched;
    the ones that fail are fetched again, and only a link that fails both
    times counts as dead. Dead means: no such host, connection refused,
    HTTP 404 / 410 / 451, or a redirect to a domain-parking page.
    Sites that block bots (403, 429, 503, Cloudflare) count as alive.
  * ADDED: links FMHY added in the last DAYS days, with the day each first
    appeared, read from the fmhy/edit git history.

Needs: python 3.9+, curl and git on PATH. No other packages.

  python3 tools/refresh.py              # everything (about 20-40 minutes)
  python3 tools/refresh.py --skip-check # only the "new links" part
  python3 tools/refresh.py --skip-added # only the dead-link part
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import functools
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = os.path.join(ROOT, 'index.html')
RAW = 'https://raw.githubusercontent.com/fmhy/edit/main/docs/'
REPO = 'https://github.com/fmhy/edit.git'
UA = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0 Safari/537.36')
LINK = re.compile(r'\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)')
PARKED = re.compile(r'(sedoparking|parkingcrew|bodis\.com|hugedomains|afternic|dan\.com|'
                    r'undeveloped\.com|domainmarket|sav\.com/domain|godaddy\.com/forsale|'
                    r'parklogic|above\.com|namecheap\.com/domains/marketplace|domainnamesales)', re.I)
DEAD_HTTP = {'404', '410', '451'}
DEAD_EXIT = {6, 7}  # could not resolve host, connection refused
# never judged: need Tor / I2P, or answer differently per country
SKIP = re.compile(r'^https?://([^/]+\.(onion|i2p)(/|$)|(play\.google\.com|apps\.apple\.com|itunes\.apple\.com|chromewebstore\.google\.com|microsoft\.com/store|apps\.microsoft\.com)/)', re.I)
# github.com/<these>/... are not repositories
GH_NOT_REPO = {'topics', 'orgs', 'apps', 'sponsors', 'marketplace', 'features', 'settings', 'collections',
               'search', 'explore', 'trending', 'users', 'login', 'about', 'pricing', 'enterprise', 'readme', 'site'}
ERROR_TITLE = re.compile(r'not.?found|\b404\b|\b410\b|no such|does ?n.?t exist|does not exist|site not found|'
                         r'deployment|no longer available|page unavailable|domain .*(expired|for sale)', re.I)


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def list_files():
    """The list files index.html loads, read from its CATS table."""
    src = open(INDEX, encoding='utf-8').read()
    block = src[src.index('const CATS = ['):src.index('].map(([key')]
    out = []
    for m in re.finditer(r"\['([a-z-]+)', '[^']*', '[A-Z]+', '[a-z]+'(?:, (?:true|false)(?:, '([^']+)')?)?", block):
        out.append(m.group(2) or m.group(1))
    return out


def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'mylinks-refresh'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8')


def urls_in(text):
    return {m.group(1) for m in LINK.finditer(text)}


# ---------------------------------------------------------------- checking
def curl(url, timeout):
    p = subprocess.run(
        ['curl', '-s', '-o', '/dev/null', '-L', '--max-redirs', '8', '-k',
         '--connect-timeout', str(min(timeout, 15)), '--max-time', str(timeout),
         '-A', UA, '-H', 'Accept: text/html,*/*', '-w', '%{http_code} %{url_effective}', url],
        capture_output=True, text=True)
    code, _, final = p.stdout.partition(' ')
    return code or '000', p.returncode, final


def page_says_gone(url):
    """Many sites answer 404 but still serve a working app; only count it when the page agrees."""
    p = subprocess.run(['curl', '-s', '-L', '-k', '--max-time', '30', '--max-filesize', '2000000', '-A', UA,
                        '-H', 'Accept: text/html,*/*', '-H', 'Accept-Language: en-US,en', url], capture_output=True)
    body = p.stdout.decode('utf-8', 'replace')
    if len(body.strip()) < 600:
        return True
    m = re.search(r'<title[^>]*>([^<]{0,200})', body, re.I)
    return bool(m and ERROR_TITLE.search(m.group(1)))


def is_dead(code, rc, final, url=None):
    if rc in DEAD_EXIT:
        return True
    if final and PARKED.search(final):
        return True
    if code in DEAD_HTTP:
        return code == '451' or url is None or page_says_gone(url)
    return False


def gh_repo_gone(url, token):
    """GitHub rate-limits link checkers; ask its API about repos instead."""
    m = re.match(r'https?://github\.com/([^/#?]+)/([^/#?]+)', url)
    if not m or not token or m.group(1).lower() in GH_NOT_REPO:
        return None
    os.environ.setdefault('GH_TOKEN', token)
    return _gh_repo_gone(m.group(1).lower(), m.group(2).lower().removesuffix('.git'), token)


_GH_LOCK = threading.Lock()
_GH_STATE = {'blocked': False}


@functools.lru_cache(maxsize=None)
def _gh_repo_gone(owner, repo, token):
    """True: repo deleted or taken down. False: it exists. None: could not tell."""
    with _GH_LOCK:  # one at a time: GitHub blocks bursts even under the hourly quota
        if _GH_STATE['blocked']:
            return None
        time.sleep(0.3)
        p = subprocess.run(['gh', 'api', '-i', 'repos/%s/%s' % (owner, repo)], capture_output=True, text=True)
    head = p.stdout.split('\n', 1)[0]
    m = re.match(r'HTTP/\S+ (\d+)', head)
    code = m.group(1) if m else ''
    if code in ('403', '429') or not code:
        _GH_STATE['blocked'] = True
        log('GitHub stopped answering (%s); remaining GitHub links are left as they are' % (code or 'no gh'))
        return None
    if code in ('200', '301', '302'):
        return False
    if code in ('404', '451'):
        return True
    return None


def check_all(urls, workers):
    urls = sorted(u for u in urls if not SKIP.match(u))
    suspects = []
    log('checking %d links with %d workers…' % (len(urls), workers))
    with cf.ThreadPoolExecutor(workers) as ex:
        for i, (u, r) in enumerate(zip(urls, ex.map(lambda u: curl(u, 25), urls)), 1):
            if is_dead(*r) or (r[0] == '429' and 'github.com/' in u):
                suspects.append(u)
            if i % 2000 == 0:
                log('  %d / %d, %d suspect' % (i, len(urls), len(suspects)))
    log('rechecking %d suspects…' % len(suspects))
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN') or \
        subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True).stdout.strip()
    dead = []
    with cf.ThreadPoolExecutor(max(8, workers // 4)) as ex:
        for u, r in zip(suspects, ex.map(lambda u: curl(u, 40), suspects)):
            if 'github.com/' in u and r[0] in ('429', '404'):
                g = gh_repo_gone(u, token)
                if g is not None:
                    if g:
                        dead.append(u)
                    continue
            if is_dead(*r, url=u):
                dead.append(u)
    return sorted(dead)


# ---------------------------------------------------------------- recent additions
def recent_additions(files, days, current):
    since = (dt.date.today() - dt.timedelta(days=days + 2)).isoformat()
    paths = ['docs/%s.md' % f for f in files]
    with tempfile.TemporaryDirectory() as tmp:
        log('cloning fmhy/edit history since %s…' % since)
        subprocess.run(['git', 'clone', '-q', '--bare', '--shallow-since=' + since, REPO, tmp + '/r'], check=True)
        git = ['git', '-C', tmp + '/r']
        oldest = subprocess.run(git + ['rev-list', '--reverse', 'HEAD'], capture_output=True, text=True, check=True).stdout.split()[0]
        base = set()
        for path in paths:
            p = subprocess.run(git + ['show', '%s:%s' % (oldest, path)], capture_output=True, text=True)
            if p.returncode == 0:
                base |= urls_in(p.stdout)
        patch = subprocess.run(git + ['log', '-p', '--reverse', '--format=@@C %cs', oldest + '..HEAD', '--'] + paths,
                               capture_output=True, text=True, check=True).stdout
    first = {}
    day = None
    for line in patch.splitlines():
        if line.startswith('@@C '):
            day = line[4:].strip()
        elif line.startswith('+') and not line.startswith('+++'):
            for u in urls_in(line):
                first.setdefault(u, day)
    cutoff = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    return {u: d for u, d in sorted(first.items()) if u in current and u not in base and d and d >= cutoff}


# ---------------------------------------------------------------- write
def js(v):
    return json.dumps(v, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def write_block(checked, total, dead, since, added):
    src = open(INDEX, encoding='utf-8').read()
    a, b = src.index('/*DATA-START*/'), src.index('/*DATA-END*/')
    head = src[a:b].split('\n')
    comment = [l for l in head[1:] if l.startswith(('/*', '   '))]
    block = '\n'.join(['/*DATA-START*/'] + comment + [
        'const LINKCHECK = %s;' % js({'checked': checked, 'total': total}),
        'const DEAD_LIST = %s;' % js(dead),
        'const ADDED = %s;' % js({'since': since, 'links': added}),
    ]) + '\n'
    open(INDEX, 'w', encoding='utf-8').write(src[:a] + block + src[b:])


def current_block():
    src = open(INDEX, encoding='utf-8').read()
    out = {}
    for name in ('LINKCHECK', 'DEAD_LIST', 'ADDED'):
        m = re.search(r'^const %s = (.*);$' % name, src, re.M)
        out[name] = json.loads(m.group(1)) if m else None
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--days', type=int, default=45, help='how far back "new" goes (default 45)')
    ap.add_argument('--workers', type=int, default=96)
    ap.add_argument('--skip-check', action='store_true', help='keep the current dead-link list')
    ap.add_argument('--skip-added', action='store_true', help='keep the current new-link list')
    args = ap.parse_args()

    files = list_files()
    log('lists: ' + ', '.join(files))
    texts = {f: fetch(RAW + f + '.md') for f in files}
    current = set().union(*(urls_in(t) for t in texts.values()))
    old = current_block()

    if args.skip_check:
        checked, total, dead = old['LINKCHECK']['checked'], old['LINKCHECK']['total'], old['DEAD_LIST']
    else:
        dead = check_all(current, args.workers)
        checked, total = dt.date.today().isoformat(), len(current)
        log('dead: %d of %d' % (len(dead), total))

    if args.skip_added:
        since, added = old['ADDED']['since'], old['ADDED']['links']
    else:
        added = recent_additions(files, args.days, current)
        since = (dt.date.today() - dt.timedelta(days=args.days)).isoformat()
        log('added in the last %d days: %d' % (args.days, len(added)))

    write_block(checked, total, dead, since, added)
    log('index.html updated')


if __name__ == '__main__':
    main()
