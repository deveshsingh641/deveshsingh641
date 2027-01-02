"""Check public project deployments and profile links without credentials."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import os, re, sys, time

sites = ["https://lecture-feedback-system.vercel.app","https://www.deveshdev.live/?project=agrisense","https://resume-roast-lemon.vercel.app","https://www.deveshdev.live/","https://gen-ai-project-beryl.vercel.app","https://sutra-weld.vercel.app"]
hosts = {urlsplit(url).hostname for url in sites} | {'github.com', 'raw.githubusercontent.com', 'skillicons.dev', 'github-profile-summary-cards.vercel.app', 'in.linkedin.com', 'www.linkedin.com', 'linkedin.com', 'x.com', 'open-meteo.com'}
links = set(sites)
for url in re.findall(r'https://[^"\s)<>]+', Path('README.md').read_text()):
    if urlsplit(url).hostname in hosts:
        links.add(url.replace('&amp;', '&'))

def check(url):
    for attempt in range(2):
        try:
            req = Request(url, headers={'User-Agent':'Byte-profile-link-check'})
            with urlopen(req, timeout=15) as response:
                data = response.read(8192)
                if not data:
                    raise ValueError('empty response')
                if url in sites and ('text/html' not in response.headers.get('Content-Type','') or 'vercel.com/login' in response.url):
                    raise ValueError('unexpected deployment response')
                return ('OK', url, response.status)
        except HTTPError as exc:
            reason = str(exc.code)
            if exc.code in (403,429) or (
                exc.code == 999 and urlsplit(url).hostname in {
                    'linkedin.com', 'www.linkedin.com', 'in.linkedin.com'
                }
            ):
                # LinkedIn returns 999 to automated clients; keep it visible as
                # blocked, not OK. Required deployments still fail if blocked.
                return ('Blocked', url, reason)
        except (ValueError, OSError) as exc:
            reason = type(exc).__name__
        if not attempt:
            time.sleep(4)
    return ('Failed', url, reason)

with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(check, sorted(links)))
with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as out:
    print('### Public link checks\n', file=out)
    for status, url, reason in results:
        print(f'- {status} ({reason}) {url}', file=out)
        if status != 'OK':
            print(f'::warning::{status} {reason} {url}')
sys.exit(any(status == 'Failed' or (status != 'OK' and url in sites) for status,url,_ in results))
