"""Refresh only the marked sections of the profile. All times are IST."""
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = 'https://raw.githubusercontent.com/deveshsingh641/deveshsingh641/main/assets/byte/'
REPOS = ('ClassIntel', 'ResumeRoast', 'Sutra', 'Dxora', 'Gen_AI_Project', 'TaskFlow')

LIGHT_PALETTE = {
    '#05101f': '#f6f8ff', '#0c304a': '#e8f0fc', '#146079': '#d8e8f3',
    '#050911': '#e7eef9', '#080d1b': '#f1f5fc', '#101336': '#dce6f5',
    '#212346': '#c4d1e6', '#383468': '#8294b6', '#090c25': '#26334d',
    '#10142a': '#c6d4e8', '#302850': '#a9b9d2', '#090b21': '#d0dced',
    '#1d2254': '#c7d5eb', '#182541': '#f7fbff', '#8b94da': '#7386b5',
    '#aab7ff': '#7186bb', '#9cb9ef': '#8ba4cc', '#9aadef': '#dce7f8',
    '#d7f2ff': '#ffffff', '#ffd7a8': '#f4d5b2', '#f3f6ff': '#1e2b45',
    '#dfdafe': '#45536e', '#80ffdf': '#157f76', '#9bffeb': '#167e75',
    '#64ffdf': '#158c80', '#5dffe2': '#19a18e', '#18a99e': '#168e83',
}


def light_theme(svg):
    for source, target in LIGHT_PALETTE.items():
        svg = svg.replace(source, target)
    return svg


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


def refresh(text, now, version="", activity=None):
    now = now.astimezone(IST)
    scene = f"""<picture>
<source media="(prefers-color-scheme: dark)" srcset="{ROOT}renders/byte-{version}.svg">
<source media="(prefers-color-scheme: light)" srcset="{ROOT}renders/byte-light-{version}.svg">
<img width="100%" src="{ROOT}renders/byte-{version}.svg" alt="Devesh Singh · Full-stack developer · Applied AI · Byte coding on the rooftop">
</picture>"""
    text = section(text, 'scene', scene)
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
        if not activity:
            raise ValueError('Missing authenticated activity snapshot')
        for repo in REPOS:
            data = activity[repo]
            sha = data['sha']
            if not re.fullmatch('[0-9a-f]{40}', sha):
                raise ValueError('Invalid SHA')
            commit = data['commit']
            when = datetime.fromisoformat(commit['committer']['date'].replace('Z', '+00:00')).astimezone(IST)
            title = commit['message'].splitlines()[0].replace(chr(96), "'").replace('@', '＠')
            if len(title) > 78:
                title = title[:75].rsplit(' ', 1)[0] + '…'
            updates.append((when, f'- {when:%d %b %Y} · **[{repo}](https://github.com/deveshsingh641/{repo}/commit/{sha})** · ' + chr(96) + title + chr(96)))
    except (KeyError, ValueError, IndexError, TypeError, AttributeError) as error:
        print('::warning::Keeping previous activity snapshot. ' + type(error).__name__)
        return text
    return section(text, 'activity', '\n'.join(row for _, row in sorted(updates, reverse=True)))


if __name__ == '__main__':
    path = Path('README.md')
    from evolution import render
    now = datetime.now(IST)
    target = Path('assets/byte/today.svg')
    activity = render(now)
    image = Path('assets/byte/today.svg').read_bytes()
    version = hashlib.sha256(image).hexdigest()[:12]
    folder = target.parent / 'renders'
    folder.mkdir(exist_ok=True)
    current = folder / f'byte-{version}.svg'
    light_current = folder / f'byte-light-{version}.svg'
    current.write_bytes(image)
    light_current.write_text(light_theme(image.decode('utf-8')), encoding='utf-8')
    for old in folder.glob('*.svg'):
        if old not in (current, light_current) and re.fullmatch(r'byte-(?:light-)?[0-9a-f]{12}\.svg', old.name):
            old.unlink()
    updated = refresh(path.read_text(encoding='utf-8'), now, version=version, activity=activity)
    path.write_text(updated, encoding='utf-8')
