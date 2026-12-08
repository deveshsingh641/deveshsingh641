"""Refresh only the marked sections of the profile. All times are IST."""
from datetime import date, datetime, timedelta, timezone
import os
import hashlib
import json
from pathlib import Path
import re
from urllib.request import urlopen

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = 'https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/'
REPOS = ('ClassIntel', 'ResumeRoast', 'Gen_AI_Project')
SCENES = ('midnight', 'morning', 'afternoon', 'evening')
PUZZLES = [
    ('Why does the slowest build come first?', '[2, 10, 3].sort()', 'The default order is lexicographic. Compare numbers directly.', '[2, 10, 3].sort((a, b) => a - b)'),
    ('Why is the first match missing?', 'const i = ["cat", "dog"].indexOf("cat");\nif (i) console.log("Found");', 'Zero is a valid index. Missing entries return -1.', 'if (i !== -1) console.log("Found");'),
    ('Why did both rows change?', 'const rows = Array(2).fill([]);\nrows[0].push(1);', 'Both entries point to one array. Create each row separately.', 'const rows = Array.from({length: 2}, () => []);'),
    ('Why did the zero score become 10?', 'const score = 0;\nconsole.log(score || 10);', 'Zero is falsy. Use a fallback only for null or undefined.', 'console.log(score ?? 10);'),
    ('Why did the original list reverse too?', 'const a = [1, 2];\nconst b = a.reverse();', 'reverse mutates its receiver. Reverse a copy.', 'const b = [...a].reverse();'),
    ('Why did map return undefined entries?', '[1, 2].map(x => { x * 2 })', 'A block needs a return statement. An expression returns implicitly.', '[1, 2].map(x => x * 2)'),
    ('Why does this crash on an empty list?', '[].reduce((sum, n) => sum + n)', 'Give reduce a starting value for an empty input.', '[].reduce((sum, n) => sum + n, 0)'),
    ('Why is this check always false?', 'const value = Number("cat");\nconsole.log(value === NaN);', 'NaN never equals itself. Check with Number.isNaN.', 'console.log(Number.isNaN(value));'),
]


def section(text, key, body):
    start, end = f'<!-- {key} -->', f'<!-- /{key} -->'
    before, rest = text.split(start)
    _, after = rest.split(end)
    return before + start + '\n' + body + '\n' + end + after


def latest(repo):
    # Anonymous requests cannot expose private repositories.
    with urlopen(f'https://api.github.com/repos/deveshsingh641/{repo}/commits/HEAD', timeout=12) as response:
        return json.load(response)


def refresh(text, now, fetch=latest, version=""):
    now = now.astimezone(IST)
    scene = SCENES[now.hour // 6]
    text = section(text, 'scene', f'<img width="100%" src="{ROOT}renders/{scene}-{version}.svg" alt="Devesh Singh · Full-stack developer · Applied AI · Byte at {scene} (IST)">\n\n<sub>{scene.title()} · Scene refreshed {now:%d %b %Y, %I:%M %p} IST</sub>')
    gear = [('keyboard', 'Mechanical keyboard', '500 contributions in a year'),
            ('monitors', 'Dual monitors', '1,000 contributions in a year'),
            ('collar', 'Gold collar', '100 stars across original public repos'),
            ('hoodie', 'Developer hoodie', '100 followers'),
            ('robot', 'Robot companion', '50 merged pull requests')]
    cache = Path('assets/byte/unlocked.json')
    earned = set(json.loads(cache.read_text())) if cache.exists() else set()
    rows = [f'| {name} | {goal} | {"✅ Earned" if key in earned else "Locked"} |'
            for key, name, goal in gear]
    count = sum(key in earned for key, _, _ in gear)
    summary = f'<summary>Byte’s gear · {count} of {len(gear)} unlocked</summary>'
    table = ['<details>', summary, '', '| Gear | Milestone | Status |', '|---|---|---|',
             *rows, '', 'Byte keeps each upgrade once earned.', '', '</details>']
    text = section(text, 'inventory', '\n'.join(table))
    week = (now.date() - date(2026, 12, 7)).days // 7
    question, code, hint, fix = PUZZLES[week % len(PUZZLES)]
    clue = ('Compare the values as strings.', 'What index does the first item have?',
            'Do both rows reference the same array?', 'Is zero a valid score?',
            'Does reverse change the original array?', 'What does the callback return?',
            'What value should the sum start with?', 'Can NaN equal itself?')[week % 8]
    text = section(text, 'puzzle', f"""<details>
<summary>🐾 <b>Byte’s weekly bug</b> · {question}</summary>

~~~js
{code}
~~~

<details>
<summary>Get a hint</summary>

{clue}

</details>

<details>
<summary>Reveal the fix</summary>

{hint}

~~~js
{fix}
~~~

<img width="160" src="{ROOT}fixed.svg" alt="Byte says all green!">

</details>
</details>""")
    updates = []
    try:
        for repo in REPOS:
            data = fetch(repo)
            sha = data['sha']
            if not re.fullmatch('[0-9a-f]{40}', sha):
                raise ValueError('Invalid SHA')
            commit = data['commit']
            when = datetime.fromisoformat(commit['committer']['date'].replace('Z', '+00:00')).astimezone(IST)
            title = commit['message'].splitlines()[0].replace(chr(96), "'").replace('@', '＠')
            if len(title) > 78:
                title = title[:75].rsplit(' ', 1)[0] + '…'
            updates.append((when, f'- {when:%d %b %Y} · **[{repo}](https://github.com/deveshsingh641/{repo}/commit/{sha})** · ' + chr(96) + title + chr(96)))
    except (OSError, KeyError, ValueError, IndexError, TypeError) as error:
        print('::warning::Keeping previous activity snapshot. ' + type(error).__name__)
        return text
    return section(text, 'activity', '\n'.join(row for _, row in sorted(updates, reverse=True)))


def scene_current(now, text, image):
    local = now.astimezone(IST)
    scene = SCENES[local.hour // 6]
    version = hashlib.sha256(image).hexdigest()[:12]
    header = text.partition('<!-- /scene -->')[0]
    published = Path('assets/byte/renders') / f'{scene}-{version}.svg'
    return (published.is_file() and published.read_bytes() == image
            and f'renders/{scene}-{version}.svg' in header
            and f'Scene refreshed {local:%d %b %Y},' in header
            and f'INDIA  /  {scene.upper()}'.encode() in image)


if __name__ == '__main__':
    path = Path('README.md')
    from evolution import render
    now = datetime.now(IST)
    target = Path('assets/byte/today.svg')
    if os.getenv('GITHUB_EVENT_NAME') in ('schedule', 'workflow_run'):
        if target.exists() and scene_current(now, path.read_text(encoding='utf-8'), target.read_bytes()):
            print('Current IST scene already published')
            raise SystemExit(0)
    render(now)
    image = Path('assets/byte/today.svg').read_bytes()
    version = hashlib.sha256(image).hexdigest()[:12]
    folder = target.parent / 'renders'
    folder.mkdir(exist_ok=True)
    current = folder / f'{SCENES[now.hour // 6]}-{version}.svg'
    current.write_bytes(image)
    for old in folder.glob('*.svg'):
        if old != current and re.fullmatch(r'(midnight|morning|afternoon|evening)-[0-9a-f]{12}\.svg', old.name):
            old.unlink()
    updated = refresh(path.read_text(encoding='utf-8'), now, version=version)
    if not scene_current(now, updated, image):
        raise RuntimeError('Scene and README do not match the IST clock')
    path.write_text(updated, encoding='utf-8')
