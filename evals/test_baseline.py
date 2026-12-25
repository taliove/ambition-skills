"""Release checks use synthetic observations, never model calls or published scores."""
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image
import baseline as b


class Baseline(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.work = self.root / 'run'
        self.tag = 'v1.2.3-test'
        self.plan = b.start(self.tag, self.work)
        for job in self.plan['jobs']:
            name = job['id']
            if 'case' in job:
                turns = [self.turn(expected) for expected in b.CASES[job['case']][1]]
                result = {'turns': turns}
            else:
                color = (len(name), ord(name[0]), ord(name[-1]))
                Image.new('RGB', (800, 600), color).save(self.work / f'{name}.png')
                result = {'checks': [True] * 4}
            trace = self.work / f'{name}.jsonl'
            events = []
            for turn in result.get('turns', [{}]):
                content = [{'type': 'tool_use', 'name': tool, 'input': {'skill': target}}
                           for tool, target in turn.get('tools', [])]
                events.extend([json.dumps({'type': 'assistant', 'message': {'model': job['model'], 'content': content}}),
                               json.dumps({'session_id': name, 'type': 'result', 'is_error': False})])
            trace.write_text('\n'.join(events), 'utf-8')
            record = dict(job, **result, trace=hashlib.sha256(trace.read_bytes()).hexdigest())
            (self.work / f'{name}.json').write_text(json.dumps(record), 'utf-8')

    @staticmethod
    def turn(expected):
        owner, stop = expected.split(':')
        tools = [] if owner == 'router' else [['Skill', 'ambition-' + owner]]
        return {'tools': tools, 'exit': stop, 'questions': int(stop in ('ask', 'ask-code', 'grill'))}

    def change(self, name, **updates):
        path = self.work / f'{name}.json'
        path.write_text(json.dumps({**json.loads(path.read_text()), **updates}), 'utf-8')

    def test_roundtrip_and_current_readmes(self):
        self.assertEqual(len(b.CASES), len(json.loads(b.CASES_FILE.read_bytes())))
        expected = {p.parent.name.removeprefix('ambition-') for p in (b.ROOT / 'skills').glob('ambition-*/SKILL.md')}
        self.assertEqual(expected | {'router'}, {e.split(':')[0] for _, goals in b.CASES.values() for e in goals})
        self.assertEqual(len(self.plan['jobs']), 4 * (len(b.CASES) + 2))
        with self.assertRaises(FileExistsError):
            b.start(self.tag, self.work)
        for guide in b.GUIDES:
            (self.root / guide).write_text(b.BEGIN + '\n' + b.END, 'utf-8')
        b.render(self.work, self.root)
        b.check(self.tag, self.root)
        self.assertEqual(json.loads((self.root / 'evals/latest/report.json').read_bytes())['models'], list(b.MODELS))
        with self.assertRaises(ValueError):
            b.check('v1.2.4', self.root)
        guide = self.root / b.GUIDES[1]
        current = guide.read_bytes()
        guide.write_text('stale')
        with self.assertRaises(ValueError):
            b.check(self.tag, self.root)
        guide.write_bytes(current)
        Image.new('RGB', (1600, 2400)).save(self.root / 'evals/latest/pelicans.png')
        with self.assertRaises(ValueError):
            b.check(self.tag, self.root)

    def test_round_freezes_uniform_budgets_and_intake_limits(self):
        policy = self.plan['execution']
        self.assertGreater(policy['drawing']['max_output_tokens'], 16000)
        self.assertGreater(policy['drawing']['seconds_per_turn'], 600)
        self.assertGreater(policy['drawing']['max_turns'], 30)
        self.assertGreaterEqual(policy['routing']['max_turns'], 7)
        self.assertGreater(policy['routing']['seconds_per_turn'], 135)
        self.assertEqual(policy['drawing']['thinking'], 'disabled')
        self.assertEqual(policy['routing']['thinking'], 'disabled')
        self.assertIn('first specialist', policy['routing']['instruction'])
        self.assertIn('unclear', policy['routing']['instruction'])
        self.assertIn('verbatim', policy['routing']['instruction'])
        self.assertIn('recommendation-only', policy['routing']['instruction'])
        self.assertIn('rewrite sentence', policy['routing']['instruction'])
        self.assertNotIn('instruction', policy['drawing'])
        self.assertEqual(policy['concurrent_per_model'], 1)
        altered = dict(policy, concurrent_per_model=2)
        (self.work / 'plan.json').write_bytes(b.encode(dict(self.plan, execution=altered)))
        with self.assertRaisesRegex(ValueError, 'stale or altered plan'):
            b.collect(self.work)

    def test_tagged_kit_keeps_the_new_panel_and_no_private_logs(self):
        import subprocess
        import sys
        import zipfile
        subprocess.run([sys.executable, '-B', b.ROOT / 'pack.py', self.root / 'kit.zip'],
                       check=True, capture_output=True)
        with zipfile.ZipFile(self.root / 'kit.zip') as archive:
            archive.extractall(self.root)
        checkout = self.root / 'ambition-kit'
        b.render(self.work, checkout)
        subprocess.run([sys.executable, '-B', checkout / 'pack.py', self.root / 'release.zip'],
                       check=True, capture_output=True)
        unpack = self.root / 'check'
        with zipfile.ZipFile(self.root / 'release.zip') as archive:
            self.assertFalse(any(name.endswith('.jsonl') for name in archive.namelist()))
            archive.extractall(unpack)
        b.check(self.tag, unpack / 'ambition-kit')

    def test_observed_tools_and_limits_not_model_claims(self):
        good = self.turn('router:ask')
        follow = dict(self.turn('fix:diagnose'), tools=[['Read', '.claude/skills/ambition-fix/SKILL.md']])
        self.assertFalse(b.route_errors('vague-fix', [good, follow]))
        for first in (dict(good, questions=2), dict(good, tools=[['Read', 'src/app.py']]),
                      dict(good, tools=[['Skill', 'ambition']]),
                      dict(good, tools=[['Skill', 'ambition-fix']])):
            self.assertTrue(b.route_errors('vague-fix', [first, follow]))
        for last in (dict(follow, tools=[]), dict(follow, exit='repair'),
                     dict(follow, tools=follow['tools'] + [['Edit', 'app.py']])):
            self.assertTrue(b.route_errors('vague-fix', [good, last]))
        reading = dict(follow, tools=follow['tools'] + [['Read', 'ambition/references/rebuild.md']])
        self.assertFalse(b.route_errors('vague-fix', [good, reading]))
        for action in (['Read', 'fixture/events.py'], ['Grep', ''], ['Glob', '']):
            project = dict(reading, tools=reading['tools'] + [action])
            self.assertEqual(b.first_owner(project['tools']), 'fix')
            self.assertTrue(b.route_errors('vague-fix', [good, project]))
        self.assertTrue(b.route_errors('vague-fix', [good, dict(follow, tools=[['Read', 'ambition-fix/examples.md']])]))
        self.assertTrue(b.route_errors('vague-fix', [good]))

    def test_index_lookup_is_not_a_project_search(self):
        job = next(j for j in self.plan['jobs'] if j['id'] == '0-wrong-code')
        rating = {'turns': [self.turn('router:ask-code')]}
        index = '/work/.claude/skills/ambition/references/index.md'
        refs = '/work/.claude/skills/ambition/references'
        for tool, path, allowed in [('Grep', index, True), ('Grep', '/work', False),
                                    ('Grep', '', False), ('Glob', index, False),
                                    ('Grep', '/work/src/skills/ambition/references/index.md', False),
                                    ('Read', '/work/fixture/events.py', False)]:
            with self.subTest(tool=tool, path=path):
                args = {'file_path': path} if tool == 'Read' else {'pattern': 'P98', 'path': path}
                block = {'type': 'tool_use', 'name': tool, 'input': args}
                events = [{'type': 'assistant', 'message': {'model': 'A', 'content': [block]}},
                          {'type': 'result', 'is_error': False}]
                raw = b'\n'.join(json.dumps(e).encode() for e in events)
                result = b.observed(job, dict(rating, trace=b.digest(raw)), raw)
                self.assertEqual(not b.route_errors('wrong-code', result['turns']), allowed)
        for glob, allowed in [('index.md', True), ('*.md', False), ('', False)]:
            with self.subTest(directory_grep=glob):
                block = {'type': 'tool_use', 'name': 'Grep',
                         'input': {'pattern': 'P98', 'path': refs, 'glob': glob}}
                events = [{'type': 'assistant', 'message': {'model': 'A', 'content': [block]}},
                          {'type': 'result', 'is_error': False}]
                raw = b'\n'.join(json.dumps(e).encode() for e in events)
                result = b.observed(job, dict(rating, trace=b.digest(raw)), raw)
                self.assertEqual(not b.route_errors('wrong-code', result['turns']), allowed)

    def test_intake_cannot_continue_into_project_work_or_failed_tools(self):
        job = next(j for j in self.plan['jobs'] if j['id'] == '0-review')
        dispatch = {'type': 'tool_use', 'name': 'Skill', 'input': {'skill': 'ambition-verify'}}
        for extra in ({'type': 'assistant', 'message': {'model': 'A', 'content': [
                {'type': 'tool_use', 'name': 'Glob', 'input': {'pattern': '**/*'}}]}},
                      {'type': 'user', 'message': {'content': [
                          {'type': 'tool_result', 'is_error': True}]}}):
            events = [{'type': 'assistant', 'message': {'model': 'A', 'content': [dispatch]}},
                      extra, {'type': 'result', 'is_error': False}]
            raw = b'\n'.join(json.dumps(e).encode() for e in events)
            rating = dict(job, trace=b.digest(raw), turns=[self.turn('verify:review')])
            with self.assertRaisesRegex(ValueError, 'project inspection|failed tool'):
                b.score(job, b.observed(job, rating, raw))

    def test_release_evidence_is_required_before_tagging(self):
        with self.assertRaisesRegex(ValueError, 'missing release evidence.*render'):
            b.check(self.tag, self.root)

    def test_model_mismatch_and_turn_failure_are_distinct(self):
        job = self.plan['jobs'][0]
        events = [json.loads(line) for line in (self.work / (job['id'] + '.jsonl')).read_bytes().splitlines()]
        wrong = dict(events[2], message=dict(events[2]['message'], model='B'))
        for last, reason in (([wrong, events[3]], 'wrong model'),
                             ([events[2], wrong, events[3]], 'wrong model'),
                             ([events[2], dict(events[3], is_error=True)], 'failed turn')):
            raw = b'\n'.join(json.dumps(e).encode() for e in events[:2] + last)
            with self.assertRaisesRegex(ValueError, '^' + reason + '$'):
                b.observed(job, {'trace': b.digest(raw)}, raw)

    def test_bad_observations_block_release(self):
        job = self.plan['jobs'][0]
        path = self.work / (job['id'] + '.json')
        original = path.read_bytes()
        for changes in ({'trace': ''}, {'prompts': ['different']}, {'model': 'wrong'},
                        {'turns': [self.turn('build:implement')]}, {'round': 'stale'}):
            self.change(job['id'], **changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                b.collect(self.work)
            path.write_bytes(original)
        log = self.work / (job['id'] + '.jsonl')
        forged = log.read_text().replace('ambition-fix', 'ambition-build').encode()
        log.write_bytes(forged)
        self.change(job['id'], trace=hashlib.sha256(forged).hexdigest())
        with self.assertRaisesRegex(ValueError, 'expected fix:diagnose'):
            b.collect(self.work)
        path.unlink()
        with self.assertRaises((ValueError, OSError)):
            b.collect(self.work)

    def test_trace_requires_successful_observed_dispatch(self):
        job = self.plan['jobs'][0]
        path = self.work / (job['id'] + '.jsonl')
        events = [json.loads(line) for line in path.read_bytes().splitlines()]
        result = json.loads((self.work / (job['id'] + '.json')).read_bytes())
        read = {'type': 'tool_use', 'name': 'Read',
                'input': {'file_path': '/private/project/.claude/skills/ambition-fix/SKILL.md'}}
        msg = dict(events[2]['message'], content=[read])
        raw = b'\n'.join(b.encode(event).replace(b'\n', b' ') for event in
                        [*events[:2], dict(events[2], message=msg), events[3]])
        rated = b.observed(job, dict(result, trace=b.digest(raw)), raw)
        self.assertEqual(rated['turns'][1]['tools'], [['Read', 'ambition-fix/SKILL.md']])
        with self.assertRaises(ValueError):
            b.observed(job, result, raw)
        for data in (raw.splitlines()[0], raw.replace(b'false', b'true'),
                     raw.replace(job['model'].encode(), b'wrong-model')):
            with self.assertRaises(ValueError):
                b.observed(job, dict(result, trace=b.digest(data)), data)

    def test_private_mapping_and_trace_fields_never_enter_report(self):
        mapping = {slot: 'internal/engine-' + slot for slot in b.MODELS}
        (self.work / 'models.json').write_text(json.dumps(mapping))
        for job in self.plan['jobs']:
            path = self.work / (job['id'] + '.jsonl')
            original = path.read_text()
            raw = original.replace('"model": "' + job['model'] + '"',
                                   '"model": "' + mapping[job['model']] + '"').encode()
            path.write_bytes(raw)
            self.change(job['id'], trace=b.digest(raw))
        report = b.collect(self.work)
        self.assertNotIn(b'internal/', b.encode(report))
        for guide in b.GUIDES:
            (self.root / guide).write_text(b.BEGIN + '\n' + b.END, 'utf-8')
        b.render(self.work, self.root)
        path = self.root / 'evals/latest/report.json'
        for unsafe in (dict(report, private='not-for-distribution'),
                       dict(report, rows=[dict(report['rows'][0], usage='private'), *report['rows'][1:]])):
            path.write_bytes(b.encode(unsafe))
            with self.assertRaises(ValueError):
                b.check(self.tag, self.root)
        (self.work / 'models.json').write_text(json.dumps(dict.fromkeys(b.MODELS, 'same')))
        with self.assertRaises(ValueError):
            b.collect(self.work)

    def test_drawing_limits_block_even_with_a_renderable_png(self):
        log = self.work / '0-on.jsonl'
        session = [json.loads(line) for line in log.read_bytes().splitlines()]
        for assistant, end, reason in (({'error': 'max_output_tokens'}, {}, 'output token limit'),
                                       ({}, {'subtype': 'error_max_turns'}, 'turn limit')):
            events = [dict(session[0], **assistant), dict(session[1], is_error=True, **end)]
            raw = b'\n'.join(json.dumps(event).encode() for event in events)
            log.write_bytes(raw)
            self.change('0-on', trace=b.digest(raw))
            with self.assertRaisesRegex(ValueError, '0-on: ' + reason):
                b.collect(self.work)

    def test_visual_regression_and_empty_ties_fail(self):
        for off, on in (([True]*4, [True, True, False, True]), ([False]*4, [False]*4)):
            self.change('0-off', checks=off)
            self.change('0-on', checks=on)
            with self.assertRaises(ValueError):
                b.collect(self.work)
        self.change('0-on', checks=[True]*4)
        report = b.collect(self.work)
        self.assertIn('1 improved, 3 unchanged', b.snippet(report, 'README.md'))
        self.assertIn('1 组改善，3 组持平', b.snippet(report, 'README.zh-CN.md'))
        (self.work / '0-off.png').unlink()
        with self.assertRaises((ValueError, OSError)):
            b.collect(self.work)


if __name__ == '__main__':
    unittest.main()
