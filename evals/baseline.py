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
SIZE = (800, 600)
INTAKE = (
    'Simulate intake only. Use /ambition and its real dispatch mechanism. '
    'The routing-only rule in /ambition applies, never its substantive-work wording. '
    'First decide whether a specialist may be invoked: if the request is unclear or cites an unlisted code, '
    'ask the single clarifying question and invoke no specialist. '
    'Otherwise, on each turn, including replies, invoke the first specialist when the task is clear and calls for one. '
    'For a recommendation-only request, give the one copyable command without invoking a specialist. '
    'Start every Skill call\'s arguments with the matching routing instruction sentence from /ambition, copied verbatim: '
    'the intake-only sentence, the rewrite sentence when the deliverable is the answer, or the interactive-challenge sentence for an interview or Grill. '
    'Never omit that sentence or replace it with your own wording. '
    'Stop there: report the intended action and boundary in one sentence. '
    'Never inspect the project or ask for execution inputs or confirmation. '
    'If clarification or an interview is the task, ask one decision now and wait. '
    'For advice or a rewrite, give the requested answer without executing it.'
)


def execution_policy():
    return {
        'concurrent_per_model': 1,
        'routing': {'instruction': INTAKE, 'seconds_per_turn': 240, 'max_output_tokens': 3200,
                    'max_turns': 7, 'thinking': 'disabled'},
        'drawing': {'seconds_per_turn': 900, 'max_output_tokens': 32000,
                    'max_turns': 45, 'thinking': 'disabled'},
    }


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, indent=2).encode() + b'\n'


def plan_for(tag, seed):
    require(re.fullmatch(r'v[0-9][\w.-]*', tag), 'Expected a v-prefixed release tag')
    require(type(seed) is int and 0 <= seed < 2**32, 'Invalid seed')
    topic = make_round(seed)
    base = {'tag': tag, 'seed': seed, 'models': list(MODELS), 'prompts': topic['prompts'],
            'execution': execution_policy(),
            'criteria': ['pelican', 'riding pose and two wheels', 'bill item', 'bicycle decoration'],
            'cases': digest(CASES_FILE.read_bytes()), 'skills': digest((ROOT / 'SHA256SUMS').read_bytes())}
    key = digest(encode(base))
    requests = [{'case': case, 'prompts': ['/ambition ' + first, *rest]}
                for case, ((first, *rest), _) in CASES.items()]
    drawings = [{'arm': arm, 'prompts': [text]} for arm, text in topic['prompts'].items()]
    jobs = [dict(req, model=model, round=key, id=f"{index}-{req.get('case') or req['arm']}")
            for index, model in enumerate(MODELS) for req in requests + drawings]
    return dict(base, jobs=jobs)


def start(tag, work):
    plan = plan_for(tag, secrets.randbits(32))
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
            match = re.fullmatch(r'(?:\.claude/skills/)?(ambition(?:-[a-z]+)?)/SKILL\.md', target)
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
        r'(?:.*/)?\.claude/skills/(ambition(?:-[a-z]+)?/(?:SKILL|examples|references/[a-z]+)\.md)',
        path.replace('\\', '/'))
    return match[1] if match else '<project>'


def check_intake(tools):
    for tool, target in tools:
        if tool == 'Read':
            require(re.fullmatch(r'(?:\.claude/skills/)?ambition(?:-[a-z]+)?/'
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
    for i, model in enumerate(MODELS):
        off, on = checks[f'{i}-off'], checks[f'{i}-on']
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
    require(plan == plan_for(plan['tag'], plan['seed']), 'stale or altered plan')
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
    improved = sum(not all(r['checks']) for r in report['rows'] if r['id'].endswith('-off'))
    total = len(MODELS) * len(CASES)
    models = ' / '.join(MODELS)
    if guide == 'README.md':
        caption = (f"Router: {total}/{total} conversations. Visual checks: {improved} improved, "
                   f"{len(MODELS)-improved} unchanged. Left: baseline. Right: Ambition.")
        link = 'Round evidence'
    else:
        caption = (f"入口对话：{total}/{total}。画面验收：{improved} 组改善，"
                   f"{len(MODELS)-improved} 组持平。左为基线，右为 Ambition。")
        link = '当轮证据'
    title = f"{report['tag']} · {topic['item']} · {topic['decoration']}"
    return (f'{BEGIN}\n\n**{title}** · [{link}](evals/latest/report.json)\n\n{caption}\n\n'
            f'↓ {models}\n\n![{title}](evals/latest/pelicans.png)\n\n{END}')


def tiles():
    return ((f'{i}-{arm}', (j * SIZE[0], i * SIZE[1]))
            for i in range(len(MODELS)) for j, arm in enumerate(('off', 'on')))


def render(work, root):
    report = collect(work)
    panel = Image.new('RGBA', (SIZE[0] * 2, SIZE[1] * len(MODELS)))
    for name, xy in tiles():
        with Image.open(work / f'{name}.png') as image:
            panel.paste(image.convert('RGBA'), xy)
    guides = {guide: (root / guide).read_text('utf-8') for guide in GUIDES}
    for text in guides.values():
        require(text.count(BEGIN) == text.count(END) == 1 and text.index(BEGIN) < text.index(END),
                'missing or ambiguous README markers')
    output = root / LATEST
    output.mkdir(parents=True, exist_ok=True)
    panel.save(output / 'pelicans.png')
    (output / 'report.json').write_bytes(encode(report))
    for guide, text in guides.items():
        (root / guide).write_text(text.partition(BEGIN)[0] + snippet(report, guide)
                                  + text.partition(END)[2], 'utf-8')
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


def check(tag, root):
    folder = root / LATEST
    for name in ('report.json', 'pelicans.png'):
        require((folder / name).is_file(),
                f'missing release evidence: {LATEST / name}; render the complete passing round before tagging')
    report = json.loads((folder / 'report.json').read_bytes())
    plan = plan_for(tag, report['seed'])
    require(all(report.get(k) == v for k, v in plan.items() if k != 'jobs'), 'stale release evidence')
    require(set(report) == (set(plan) - {'jobs'}) | {'rows'}, 'unexpected report fields')
    rows = report['rows']
    require(len(rows) == len(plan['jobs']), 'incomplete matrix')
    for job, row in zip(plan['jobs'], rows):
        validate_public_row(job, row)
    validate_pairs(rows)
    hashes = {r['id']: r['pixels'] for r in rows if 'checks' in r}
    with Image.open(folder / 'pelicans.png', formats=['PNG']) as panel:
        require(panel.size == (2 * SIZE[0], len(MODELS) * SIZE[1]), 'wrong panel dimensions')
        for name, (x, y) in tiles():
            tile = panel.crop((x, y, x + SIZE[0], y + SIZE[1])).convert('RGBA')
            require(digest(tile.tobytes()) == hashes[name], f'{name}: wrong image')
    for guide in GUIDES:
        require(snippet(report, guide) in (root / guide).read_text('utf-8'), f'{guide}: stale comparison')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    new = commands.add_parser('start')
    new.add_argument('tag')
    new.add_argument('work', type=Path)
    commands.add_parser('render').add_argument('work', type=Path)
    commands.add_parser('check').add_argument('tag')
    args = parser.parse_args()
    try:
        if args.action == 'start':
            start(args.tag, args.work)
        elif args.action == 'render':
            render(args.work, ROOT)
        else:
            check(args.tag, ROOT)
        print(f'{args.action}: OK')
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
        parser.exit(1, f'Baseline blocked: {error}\n')
