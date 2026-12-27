"""Offline release baseline. Keep prompts separate from scoring and raw traces private."""
import argparse
import hashlib
import json
import re
import secrets
from pathlib import Path

from PIL import Image
from pelican import MODELS, make_round

ROOT = Path(__file__).resolve().parents[1]
CASES_FILE = ROOT / 'evals/router.json'
CASES = {name: (prompts, expected) for name, prompts, expected in json.loads(CASES_FILE.read_bytes())}
GUIDES = ('README.md', 'README.zh-CN.md')
BEGIN, END = '<!-- baseline:start -->', '<!-- baseline:end -->'
LATEST = Path('evals/latest')
RELEASES = Path('evals/releases.json')
PANEL_LOCAL = 'evals/latest/pelicans.png'
PANEL_ASSET = 'https://github.com/taliove/ambition-skills/releases/download/{tag}/pelicans.png'
SIZE = (800, 600)
INTAKE = (
    'Simulate intake only: dispatch and answer at the routing layer, never do the substantive work. '
    'Use /ambition and its real dispatch mechanism. '
    'The routing-only rule in /ambition applies, never its substantive-work wording. '
    'First decide whether a specialist may be invoked: if the request is unclear or cites an unlisted code, '
    'ask the single clarifying question and invoke no specialist. '
    'Otherwise, on each turn, including replies, invoke the first specialist when the task is clear and calls for one. '
    'For a recommendation-only request (one that only asks which command or workflow fits), give the one copyable command without invoking a specialist. '
    'Start every Skill call\'s arguments with the matching routing instruction sentence from /ambition, copied verbatim: '
    'the answer sentence when the deliverable is the answer itself (a rewrite or coaching prompt, a recommendation, a level audit, a lesson or a learning report), '
    'the interactive-challenge sentence for an interview or Grill, or the intake-only sentence otherwise. '
    'Those sentences are: for an interview or Grill, "Give a counterexample and trade-off from the request, ask one decision now, then wait. Do not inspect the project."; '
    'when the deliverable is the answer, "Intake only. The requested answer is the deliverable: give it now without executing it. No project tools or questions for evidence."; '
    'otherwise, "Intake only. Reply with the intended outcome and stopping point in one sentence. No project tools, questions or requests for evidence." '
    'Never omit that sentence or replace it with your own wording. '
    'Stop there: report the intended action and boundary in one sentence. '
    'Never inspect the project or ask for execution inputs or confirmation. '
    'If clarification or an interview is the task, ask one decision now and wait; the reply itself is that question or challenge answer, not a description of it. '
    'For advice, a rewrite, a lesson or a learning report, give the requested answer without executing it.'
)


def execution_policy():
    return {
        'concurrent_per_model': 1,
        'routing': {'instruction': INTAKE, 'seconds_per_turn': 240, 'max_output_tokens': 3200,
                    'max_turns': 7, 'thinking': 'disabled'},
        'drawing': {'seconds_per_turn': 1800, 'max_output_tokens': 32000,
                    'max_turns': 60, 'thinking': 'disabled'},
    }


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, indent=2).encode() + b'\n'


def load_baselines(root=ROOT):
    data = json.loads((root / 'evals/baselines.json').read_bytes())
    require(isinstance(data, dict) and set(data) == {'shared', 'skills'}, 'invalid baseline file')
    definitions = data['skills']
    require(isinstance(definitions, dict) and definitions, 'missing skill baselines')
    for skill, entry in definitions.items():
        require(isinstance(entry, dict) and set(entry) == {'cases', 'drawing'}, f'{skill}: invalid baseline entry')
        require(type(entry['drawing']) is bool, f'{skill}: invalid drawing flag')
        cases = entry['cases']
        require(isinstance(cases, list) and cases and len(set(cases)) == len(cases)
                and all(case in CASES for case in cases), f'{skill}: invalid baseline cases')
    shared = data['shared']
    require(isinstance(shared, dict), 'invalid shared files')
    for path, owners in shared.items():
        require(isinstance(owners, list) and owners and all(owner in definitions for owner in owners),
                f'{path}: invalid shared owners')
    return data


def skill_digests(root=ROOT):
    definitions = load_baselines(root)
    owned = {skill: [] for skill in definitions['skills']}
    for line in (root / 'SHA256SUMS').read_text('utf-8').splitlines():
        require('  ' in line, 'invalid checksum line')
        checksum, path = line.split('  ', 1)
        require(re.fullmatch('[0-9a-f]{64}', checksum), f'invalid checksum for {path}')
        if Path(path).name == 'LICENSE':
            continue
        targets = definitions['shared'].get(path, [path.split('/')[0]])
        for skill in targets:
            require(skill in owned, f'unknown skill for {path}: {skill}')
            owned[skill].append(f'{checksum}  {path}\n')
    require(all(owned.values()), 'skill without baseline files')
    return {skill: digest(''.join(sorted(files)).encode()) for skill, files in owned.items()}


def load_releases(root=ROOT):
    path = root / RELEASES
    if not path.exists():
        return []
    data = json.loads(path.read_bytes())
    require(isinstance(data, dict) and set(data) == {'releases'} and isinstance(data['releases'], list),
            'invalid release history')
    for entry in data['releases']:
        require(isinstance(entry, dict) and set(entry) == {'tag', 'skills'}
                and isinstance(entry['skills'], dict), 'invalid release entry')
    return data['releases']


def previous_skills(root=ROOT):
    releases = load_releases(root)
    return releases[-1]['skills'] if releases else None


def changed_skills(current, previous):
    if previous is None:
        return sorted(current)
    return sorted(skill for skill in current if previous.get(skill) != current[skill])


def scope_for(changed, requested, definitions):
    if requested is None:
        return list(changed)
    if requested == 'all':
        return sorted(definitions['skills'])
    require(isinstance(requested, list), 'invalid skill list')
    unknown = [skill for skill in requested if skill not in definitions['skills']]
    require(not unknown, 'unknown skill: ' + ', '.join(unknown))
    return sorted(set(changed) | set(requested))


def drawing_for(changed, definitions, choice):
    if choice is not None:
        require(type(choice) is bool, 'invalid drawing choice')
        return choice
    return any(definitions['skills'][skill]['drawing'] for skill in changed)


def plan_for(tag, seed, scope, drawing):
    require(re.fullmatch(r'v[0-9][\w.-]*', tag), 'Expected a v-prefixed release tag')
    require(type(seed) is int and 0 <= seed < 2**32, 'Invalid seed')
    definitions = load_baselines()
    require(isinstance(scope, list) and scope == sorted(set(scope)), 'invalid scope')
    require(all(skill in definitions['skills'] for skill in scope), 'unknown skill in scope')
    require(type(drawing) is bool, 'invalid drawing flag')
    topic = make_round(seed)
    names = [case for case in CASES
             if any(case in definitions['skills'][skill]['cases'] for skill in scope)]
    base = {'tag': tag, 'seed': seed, 'models': list(MODELS), 'prompts': topic['prompts'],
            'execution': execution_policy(),
            'criteria': ['pelican', 'riding pose and two wheels', 'bill item', 'bicycle decoration'],
            'cases': digest(CASES_FILE.read_bytes()),
            'baselines': digest(encode(definitions)),
            'skills': skill_digests(), 'scope': scope, 'drawing': drawing}
    key = digest(encode(base))
    requests = [{'case': case, 'prompts': ['/ambition ' + CASES[case][0][0], *CASES[case][0][1:]]}
                for case in names]
    drawings = ([{'arm': arm, 'prompts': [text]} for arm, text in topic['prompts'].items()]
                if drawing else [])
    jobs = [dict(req, model=model, round=key, id=f"{index}-{req.get('case') or req['arm']}")
            for index, model in enumerate(MODELS) for req in requests + drawings]
    return dict(base, jobs=jobs)


def resolve_skills(names, definitions):
    resolved = []
    for name in names:
        skill = name if name in definitions['skills'] else 'ambition-' + name
        require(skill in definitions['skills'], f'unknown skill: {name}')
        resolved.append(skill)
    return resolved


def start(tag, work, skills=None, drawing=None, root=ROOT):
    definitions = load_baselines()
    current = skill_digests()
    changed = changed_skills(current, previous_skills(root))
    scope = scope_for(changed, skills, definitions)
    plan = plan_for(tag, secrets.randbits(32), scope, drawing_for(changed, definitions, drawing))
    work.mkdir(parents=True, exist_ok=False)
    (work / 'plan.json').write_bytes(encode(plan))
    return plan


def first_owner(tools):
    owners = []
    for tool, target in tools:
        if tool == 'Skill':
            name = target.removeprefix('/')
            require(name != 'ambition', 'router dispatched to itself')
        elif tool == 'Read':
            if target in ('ambition/references/index.md', 'ambition/references/contract.md',
                          'ambition/references/rebuild.md'):
                continue
            match = re.fullmatch(r'(?:\.claude/skills/)?(ambition(?:-[a-z]+)*)/SKILL\.md', target)
            if not match and owners:
                continue
            require(match, 'unexpected project read before dispatch')
            name = match[1]
        elif tool == 'Grep' and target == 'ambition/references/index.md':
            continue
        elif owners and tool in ('Grep', 'Glob'):
            continue
        else:
            raise ValueError(f'unexpected tool: {tool}')
        if name != 'ambition':
            require(name.startswith('ambition-'), 'unexpected skill')
            owners.append(name.removeprefix('ambition-'))
    require(len(set(owners)) <= 1, 'continued past first specialist')
    return owners[0] if owners else 'router'


def instruction_path(path):
    match = re.fullmatch(
        r'(?:.*/)?\.claude/skills/(ambition(?:-[a-z]+)*/(?:SKILL|examples|references/[a-z]+)\.md)',
        path.replace('\\', '/'))
    return match[1] if match else '<project>'


def check_intake(tools):
    for tool, target in tools:
        if tool == 'Read':
            require(re.fullmatch(r'(?:\.claude/skills/)?ambition(?:-[a-z]+)*/'
                                 r'(?:SKILL|examples|references/[a-z]+)\.md', target),
                    'project inspection during intake')
        elif tool in ('Grep', 'Glob'):
            require(tool == 'Grep' and target == 'ambition/references/index.md',
                    'project inspection during intake')
        elif tool == 'FailedTool':
            raise ValueError('failed tool during intake')


def route_errors(case, turns):
    expected = CASES[case][1]
    if not isinstance(turns, list) or len(turns) != len(expected):
        return [f'{case}: expected {len(expected)} turns']
    errors = []
    for i, (turn, goal) in enumerate(zip(turns, expected), 1):
        try:
            require(isinstance(turn['tools'], list), 'missing tool trace')
            check_intake(turn['tools'])
            owner = first_owner(turn['tools'])
            actual = f"{owner}:{turn['exit']}"
            questions = turn['questions']
            count = int(goal in ('router:ask', 'router:ask-code', 'discover:grill'))
            require(actual == goal and type(questions) is int and questions == count,
                    f'expected {goal} ({count} questions), got {actual} ({questions})')
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            errors.append(f'{case} turn {i}: {exc}')
    return errors


def score(job, result):
    require(all(result.get(k) == v for k, v in job.items()), 'wrong job, prompt or round')
    trace = result['trace']
    require(isinstance(trace, str) and re.fullmatch('[0-9a-f]{64}', trace), 'missing trace digest')
    row = {'id': job['id'], 'trace': trace, 'input': digest(encode(job))}
    if 'case' in job:
        errors = route_errors(job['case'], result['turns'])
        require(not errors, '; '.join(errors))
        public = [{'owner': first_owner(turn['tools']), 'exit': turn['exit'], 'questions': turn['questions']}
                  for turn in result['turns']]
        return dict(row, turns=public)
    checks = result['checks']
    require(isinstance(checks, list) and len(checks) == 4 and all(type(v) is bool for v in checks),
            'need four blind visual checks')
    return dict(row, checks=checks)


def validate_pairs(rows):
    require(len({r['trace'] for r in rows}) == len(rows), 'reused trace')
    checks = {r['id']: r['checks'] for r in rows if 'checks' in r}
    if not checks:
        return
    for i, model in enumerate(MODELS):
        off, on = checks.get(f'{i}-off'), checks.get(f'{i}-on')
        require(off is not None and on is not None, f'{model}: incomplete drawing pair')
        require(all(on), f'{model}: regression or incomplete drawing: off={off}, on={on}')


def observed(job, result, raw, mapping=None):
    """Derive tool calls from private stream-json, not the model's description."""
    require(digest(raw) == result['trace'], 'trace digest mismatch')
    expected = job['model'] if mapping is None else mapping[job['model']]
    turns, calls, models = [], [], set()
    output_limited = False
    for line in raw.splitlines():
        event = json.loads(line)
        if event['type'] == 'assistant':
            output_limited |= event.get('error') == 'max_output_tokens'
            msg = event['message']
            models.add(msg['model'])
            for block in msg['content']:
                if block.get('type') != 'tool_use':
                    continue
                name, args = block['name'], block['input']
                if name in ('Read', 'Grep'):
                    path = args.get('path' if name == 'Grep' else 'file_path') or ''
                    target = instruction_path(path)
                    if (name == 'Grep' and target == '<project>' and args.get('glob') == 'index.md'
                            and path.replace('\\', '/').rstrip('/').endswith(
                                '/.claude/skills/ambition/references')):
                        target = 'ambition/references/index.md'
                else:
                    target = args.get('skill', '')
                calls.append([name, target])
        elif event['type'] == 'user' and 'case' in job:
            content = event.get('message', {}).get('content', [])
            if isinstance(content, list) and any(isinstance(item, dict) and item.get('type') == 'tool_result'
                                                and item.get('is_error') for item in content):
                calls.append(['FailedTool', ''])
        elif event['type'] == 'result':
            require(event.get('subtype') != 'error_max_turns', 'turn limit')
            require(event['is_error'] is False, 'output token limit' if output_limited else 'failed turn')
            require(models == {expected}, 'wrong model')
            output_limited = False
            turns.append(calls)
            calls, models = [], set()
    require(not models and len(turns) == len(job['prompts']), 'incomplete trace')
    if 'arm' in job:
        return result
    ratings = result['turns']
    require(len(ratings) == len(turns), 'incomplete grading')
    return dict(result, turns=[{'tools': tools, 'exit': rating['exit'], 'questions': rating['questions']}
                               for tools, rating in zip(turns, ratings)])


def collect(work):
    plan = json.loads((work / 'plan.json').read_bytes())
    require(plan == plan_for(plan['tag'], plan['seed'], plan['scope'], plan['drawing']), 'stale or altered plan')
    private = work / 'models.json'
    mapping = json.loads(private.read_bytes()) if private.exists() else {m: m for m in MODELS}
    require(isinstance(mapping, dict) and set(mapping) == set(MODELS)
            and all(isinstance(v, str) and v.strip() for v in mapping.values())
            and len(set(mapping.values())) == len(MODELS), 'invalid private model mapping')
    rows, errors = [], []
    for job in plan['jobs']:
        name = job['id']
        try:
            result = json.loads((work / f'{name}.json').read_bytes())
            row = score(job, observed(job, result, (work / f'{name}.jsonl').read_bytes(), mapping))
            if 'arm' in job:
                with Image.open(work / f'{name}.png', formats=['PNG']) as image:
                    require(image.size == SIZE, 'expected 800x600')
                    pixels = image.convert('RGBA').tobytes()
                row = dict(row, pixels=digest(pixels))
            rows.append(row)
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            errors.append(f"{job['model']} {name}: {exc}")
    require(not errors, '\n'.join(errors))
    validate_pairs(rows)
    return {**{k: v for k, v in plan.items() if k != 'jobs'}, 'rows': rows}


def snippet(report, guide):
    topic = make_round(report['seed'])
    routed = sum(1 for r in report['rows'] if 'turns' in r)
    improved = sum(not all(r['checks']) for r in report['rows'] if r['id'].endswith('-off'))
    models = ' / '.join(MODELS)
    if guide == 'README.md':
        router = f'Router: {routed}/{routed} conversations.' if routed else 'Router: not run.'
        caption = (f"{router} Visual checks: {improved} improved, "
                   f"{len(MODELS)-improved} unchanged. Left: baseline. Right: Ambition.")
        link = 'Round evidence'
    else:
        router = f'入口对话：{routed}/{routed}。' if routed else '入口对话：本轮未运行。'
        caption = (f"{router}画面验收：{improved} 组改善，"
                   f"{len(MODELS)-improved} 组持平。左为基线，右为 Ambition。")
        link = '当轮证据'
    title = f"{report['tag']} · {topic['item']} · {topic['decoration']}"
    evidence = f'https://github.com/taliove/ambition-skills/blob/{report["tag"]}/evals/latest/report.json'
    image = PANEL_ASSET.format(tag=report['tag'])
    return (f'{BEGIN}\n\n**{title}** · [{link}]({evidence})\n\n{caption}\n\n'
            f'↓ {models}\n\n![{title}]({image})\n\n{END}')


def offline_snippet(report, guide):
    return snippet(report, guide).replace(PANEL_ASSET.format(tag=report['tag']), PANEL_LOCAL)


def tiles():
    return ((f'{i}-{arm}', (j * SIZE[0], i * SIZE[1]))
            for i in range(len(MODELS)) for j, arm in enumerate(('off', 'on')))


def markers(text):
    require(text.count(BEGIN) == text.count(END) == 1 and text.index(BEGIN) < text.index(END),
            'missing or ambiguous README markers')


def update_releases(root, report):
    releases = load_releases(root)
    entry = {'tag': report['tag'], 'skills': report['skills']}
    if releases and releases[-1]['tag'] == report['tag']:
        releases[-1] = entry
    else:
        require(all(item['tag'] != report['tag'] for item in releases), 'tag already released')
        releases.append(entry)
    path = root / RELEASES
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encode({'releases': releases}))


def render(work, root):
    report = collect(work)
    guides = {guide: (root / guide).read_text('utf-8') for guide in GUIDES}
    for text in guides.values():
        markers(text)
    output = root / LATEST
    output.mkdir(parents=True, exist_ok=True)
    if report['drawing']:
        panel = Image.new('RGBA', (SIZE[0] * 2, SIZE[1] * len(MODELS)))
        for name, xy in tiles():
            with Image.open(work / f'{name}.png') as image:
                panel.paste(image.convert('RGBA'), xy)
        panel.save(output / 'pelicans.png')
        for guide, text in guides.items():
            (root / guide).write_text(text.partition(BEGIN)[0] + snippet(report, guide)
                                      + text.partition(END)[2], 'utf-8')
    (output / 'report.json').write_bytes(encode(report))
    update_releases(root, report)
    check(report['tag'], root)


def validate_public_row(job, row):
    fields = {'turns'} if 'case' in job else {'checks', 'pixels'}
    require(set(row) == {'id', 'trace', 'input'} | fields, 'unexpected result fields')
    require(row['id'] == job['id'] and row['input'] == digest(encode(job)), 'wrong job or input')
    require(re.fullmatch('[0-9a-f]{64}', row['trace']), 'invalid trace digest')
    if 'case' in job:
        expected = [{'owner': owner, 'exit': stop, 'questions': int(stop in ('ask', 'ask-code', 'grill'))}
                    for owner, stop in (goal.split(':') for goal in CASES[job['case']][1])]
        require(encode(row['turns']) == encode(expected), 'incorrect public routing record')
    else:
        score(job, {**job, **row})


def check(tag, root, online=True):
    folder = root / LATEST
    for name in ('report.json', 'pelicans.png'):
        require((folder / name).is_file(),
                f'missing release evidence: {LATEST / name}; render the complete passing round before tagging')
    report = json.loads((folder / 'report.json').read_bytes())
    plan = plan_for(tag, report['seed'], report['scope'], report['drawing'])
    require(all(report.get(k) == v for k, v in plan.items() if k != 'jobs'), 'stale release evidence')
    require(set(report) == (set(plan) - {'jobs'}) | {'rows'}, 'unexpected report fields')
    rows = report['rows']
    require(len(rows) == len(plan['jobs']), 'incomplete matrix')
    for job, row in zip(plan['jobs'], rows):
        validate_public_row(job, row)
    validate_pairs(rows)
    releases = load_releases(root)
    matches = [i for i, entry in enumerate(releases) if entry['tag'] == tag]
    require(matches, f'missing release record for {tag}')
    index = matches[0]
    require(releases[index]['skills'] == report['skills'], 'stale release record')
    previous = releases[index - 1]['skills'] if index else None
    changed = changed_skills(report['skills'], previous)
    missing = sorted(set(changed) - set(report['scope']))
    require(not missing, 'scope skips changed skills: ' + ', '.join(missing))
    with Image.open(folder / 'pelicans.png', formats=['PNG']) as panel:
        require(panel.size == (2 * SIZE[0], len(MODELS) * SIZE[1]), 'wrong panel dimensions')
        if report['drawing']:
            hashes = {r['id']: r['pixels'] for r in rows if 'checks' in r}
            for name, (x, y) in tiles():
                tile = panel.crop((x, y, x + SIZE[0], y + SIZE[1])).convert('RGBA')
                require(digest(tile.tobytes()) == hashes[name], f'{name}: wrong image')
    for guide in GUIDES:
        text = (root / guide).read_text('utf-8')
        markers(text)
        if report['drawing']:
            expected = snippet(report, guide) if online else offline_snippet(report, guide)
            require(expected in text, f'{guide}: stale comparison')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    new = commands.add_parser('start')
    new.add_argument('tag')
    new.add_argument('work', type=Path)
    choice = new.add_mutually_exclusive_group()
    choice.add_argument('--skills', help='comma-separated extra skill baselines to run')
    choice.add_argument('--all', action='store_true', help='run every skill baseline')
    choice.add_argument('--drawing', action='store_true', default=None)
    choice.add_argument('--no-drawing', dest='drawing', action='store_false')
    commands.add_parser('render').add_argument('work', type=Path)
    commands.add_parser('check').add_argument('tag')
    args = parser.parse_args()
    try:
        if args.action == 'start':
            requested = None
            if args.all:
                requested = 'all'
            elif args.skills:
                names = [name.strip() for name in args.skills.split(',') if name.strip()]
                requested = resolve_skills(names, load_baselines())
            plan = start(args.tag, args.work, requested, args.drawing)
            print(f"scope: {', '.join(plan['scope']) or 'none'}; drawing: {'yes' if plan['drawing'] else 'no'}")
        elif args.action == 'render':
            render(args.work, ROOT)
        else:
            check(args.tag, ROOT)
        print(f'{args.action}: OK')
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
        parser.exit(1, f'Baseline blocked: {error}\n')
