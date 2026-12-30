"""Decorate Byte's existing rooftop without requesting the visitor's location."""
import json
import os
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

BASE = Path('assets/byte')
CACHE = BASE / 'unlocked.json'
USER = 'deveshsingh641'
LIMITS = {'collar': ('stars', 100), 'keyboard': ('contributions', 500),
          'monitors': ('contributions', 1000), 'hoodie': ('followers', 100),
          'robot': ('merged', 50)}


def request(url, query=None):
    req = Request(url, headers={'User-Agent': 'Byte-profile'})
    if query:
        assert url == 'https://api.github.com/graphql'
        req.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
        req.add_header('Content-Type', 'application/json')
        req.data = json.dumps({'query': query}).encode()
    with urlopen(req, timeout=12) as response:
        return json.load(response)


def metrics():
    query = """{
      user(login:"deveshsingh641"){
        followers{totalCount}
        pullRequests(states:MERGED){totalCount}
        contributionsCollection{contributionCalendar{totalContributions}}
        repositories(first:100,privacy:PUBLIC,ownerAffiliations:[OWNER],isFork:false){
          nodes{stargazerCount}
        }
      }
      classIntel: repository(owner:"deveshsingh641",name:"ClassIntel"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
      resumeRoast: repository(owner:"deveshsingh641",name:"ResumeRoast"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
      genAIProject: repository(owner:"deveshsingh641",name:"Gen_AI_Project"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
      sutra: repository(owner:"deveshsingh641",name:"Sutra"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
      dxora: repository(owner:"deveshsingh641",name:"Dxora"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
      taskFlow: repository(owner:"deveshsingh641",name:"TaskFlow"){
        defaultBranchRef{target{... on Commit{oid committedDate messageHeadline}}}
      }
    }"""
    response = request('https://api.github.com/graphql', query)['data']
    user = response['user']
    activity = {}
    for name, alias in (
        ('ClassIntel', 'classIntel'),
        ('ResumeRoast', 'resumeRoast'),
        ('Sutra', 'sutra'),
        ('Dxora', 'dxora'),
        ('Gen_AI_Project', 'genAIProject'),
        ('TaskFlow', 'taskFlow'),
    ):
        repository = response.get(alias) or {}
        target = ((repository.get('defaultBranchRef') or {}).get('target') or {})
        if target:
            activity[name] = {
                'sha': target['oid'],
                'commit': {
                    'committer': {'date': target['committedDate']},
                    'message': target['messageHeadline']
                }
            }
    return dict(stars=sum(r['stargazerCount'] for r in user['repositories']['nodes']),
                followers=user['followers']['totalCount'], merged=user['pullRequests']['totalCount'],
                contributions=user['contributionsCollection']['contributionCalendar']['totalContributions'],
                activity=activity)


def unlock(previous, counts):
    return sorted(set(previous) | {k for k, (metric, threshold) in LIMITS.items()
                                   if counts.get(metric, 0) >= threshold})


def weather():
    url = ('https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.21'
           '&current=weather_code')
    return int(request(url)['current']['weather_code'])


def decorate(svg, today, code, earned):
    sky, gear = '', ''
    month = today.month
    if code is not None and code >= 2:
        sky += '<path d="M580 99h128m-95-13h61m329 25h158m-115-14h76" stroke="#dbdeff" opacity=".6" stroke-width="14"/>'
    if code is not None and code >= 51:
        snow = code in (71,73,75,77,85,86)
        sky += '<g class="drops" stroke="#c3edff" opacity=".65" stroke-width="3">'
        for j in range(52):
            sky += f'<path d="M{600+j*83%602} {j*47%219}l{0 if snow else -4} {4 if snow else 10}"/>'
        sky += '</g>'
    if code is not None and code >= 95:
        sky += '<path class="star" fill="#ffeb95" d="M651 103l-24 37h15l-9 25 35-39h-18l13-23Z"/>'
    if month in (12, 1, 2):
        colors = ['#ff849d','#ffda77','#7ff3de']
        sky += '<path d="M576 4Q867 53 1200 4" fill="none" stroke="#8982c2" stroke-width="2"/>'
        for j in range(16):
            y = round(7 + 23*(1-((j-7.5)/7.5)**2))
            sky += f'<rect class="star" x="{583+40*j}" y="{y}" width="9" height="12" fill="{colors[j%3]}"/>'
    else:
        color = '#ffb5dc' if month <= 5 else '#76ebc2' if month <= 9 else '#ffa45e'
        for j in range(13):
            sky += f'<path class="bubble" fill="{color}" d="M{608+j*44} {40+j*47%150}h10v5h-5v5h-5Z"/>'
    if 'hoodie' in earned:
        gear += '<path fill="#7760d7" d="M814 202h111v32H814Z"/><path stroke="#fff" stroke-width="4" d="M849 202v19m30-19v19"/>'
    if 'collar' in earned:
        gear += '<path stroke="#ffc642" stroke-width="10" d="M827 193h82"/><circle cx="868" cy="201" r="8" fill="#ffed91"/>'
    if 'monitors' in earned:
        for x in (571, 1059):
            gear += f'<g transform="translate({x} 164)"><path d="M52 65v26H26h52" stroke="#928add" stroke-width="7"/><rect width="104" height="65" fill="#161837" stroke="#9692ed" stroke-width="5"/><path d="M14 18h70M14 31h46M14 44h60" stroke="#6ffadb" stroke-width="5"/></g>'
    if 'keyboard' in earned:
        gear += '<path stroke="#b5a1ff" stroke-width="12" d="M713 249h132"/><path stroke="#272865" stroke-width="8" stroke-dasharray="7 3" d="M714 249h130"/>'
    if 'robot' in earned:
        gear += '<g class="bubble"><path fill="#95caff" d="M976 177h55v39h-55Z"/><path fill="#121738" d="M981 183h45v24h-45Z"/><path stroke="#7affd5" stroke-width="6" d="M992 190v9m22-9v9"/></g>'
    css = '<style>@media(prefers-reduced-motion:no-preference){@keyframes rain{to{transform:translate(-8px,24px)}}.drops{animation:rain 1.3s linear infinite}}</style>'
    result = svg.replace('</defs>', css+'</defs>').replace('<g transform="translate(794',sky+'<g transform="translate(794').replace('<g class="bubble"><path d="M767',gear+'<g class="bubble"><path d="M767')
    ElementTree.fromstring(result)
    return result


def render(now):
    earned = json.loads(CACHE.read_text()) if CACHE.exists() else []
    activity = {}
    try:
        data = metrics()
        earned = unlock(earned, data)
        activity = data.get('activity', {})
    except Exception as exc:
        print('::warning::Milestones unavailable, keeping existing unlocks', type(exc).__name__)
    CACHE.write_text(json.dumps(earned)+'\n')
    try:
        code = weather()
    except Exception as exc:
        code = None
        print('::warning::Using seasonal scene only', type(exc).__name__)
    name = 'rooftop'
    source = (BASE / (name+'.svg')).read_text()
    (BASE / 'today.svg').write_text(decorate(source, now, code, earned))
    return activity
    print('Scene', name, 'weather code', code, 'unlocks', earned)
