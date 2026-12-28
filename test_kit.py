"""Exercise the public project skill surface, not model keyword matching."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / 'skills'
ENTRY = SKILLS / 'ambition/SKILL.md'


class Navigation(unittest.TestCase):
    def test_protocols_resolve_offline(self):
        pending = [ENTRY]
        seen = set()
        while pending:
            path = pending.pop().resolve()
            if path in seen:
                continue
            self.assertTrue(path.is_relative_to(SKILLS.resolve()))
            self.assertTrue(path.is_file(), f'missing reference: {path}')
            seen.add(path)
            pending.extend(path.parent / link for link in re.findall(
                r'\]\(([^)]+\.md)\)', path.read_text('utf-8')))
        index = (ENTRY.parent / 'references/index.md').read_text('utf-8')
        codes = re.findall(r'^\| ([AP]\d\d) \|', index, re.M)
        expected = [f'{letter}{n:02}' for letter, size in [('A', 24), ('P', 48)]
                    for n in range(1, size + 1)]
        self.assertCountEqual(expected, codes)
        for line in index.splitlines():
            if re.match(r'^\| [AP]\d\d \|', line):
                target = line.split('|')[3].strip()
                self.assertIn(SKILLS / f'ambition-{target}/SKILL.md', seen)

    def test_baseline_skill_is_routed_with_dedicated_cases(self):
        entry = (SKILLS / 'ambition/SKILL.md').read_text('utf-8')
        self.assertIn('[/ambition-baseline](../ambition-baseline/SKILL.md)', entry)
        index = (ENTRY.parent / 'references/index.md').read_text('utf-8')
        for code in ('A22', 'P41', 'P42'):
            self.assertIn(f'| {code} |', index)
        definitions = json.loads((ROOT / 'evals/baselines.json').read_text('utf-8'))
        self.assertEqual(definitions['skills']['ambition-baseline']['cases'],
                         ['baseline', 'baseline-revise'])
        self.assertIn('ambition-baseline', definitions['shared']['ambition/references/contract.md'])
        self.assertTrue({'baseline', 'baseline-revise'} <= set(definitions['skills']['ambition']['cases']))
        router = ROOT / 'evals/router.json'
        if router.exists():
            cases = {name for name, *_ in json.loads(router.read_text('utf-8'))}
            self.assertTrue({'baseline', 'baseline-revise'} <= cases)

    def test_baseline_skill_schema_and_references_cover_the_machine(self):
        schema = (SKILLS / 'ambition-baseline/references/schema.md').read_text('utf-8')
        for layer in ('Definition', 'Spec', 'Rationale', 'Carry', 'Revision', 'Checks'):
            self.assertIn(f'## {layer}', schema)
        for term in ('source tier', 'counterexample', 'geometry', 'MAJOR.MINOR.PATCH', 'annotation'):
            self.assertIn(term, schema)
        aesthetics = (SKILLS / 'ambition-baseline/references/aesthetics.md').read_text('utf-8')
        for term in ('Horizontal axis', 'Golden section', 'Apple Human Interface Guidelines',
                     'Rationale markers', 'Dimensions beyond brand'):
            self.assertIn(term, aesthetics)
        for name in ('ambition-design', 'ambition-audit-ui', 'ambition-closeout'):
            self.assertIn('ambition-baseline', (SKILLS / name / 'SKILL.md').read_text('utf-8'))

    def test_swarm_skill_declares_shapes_and_accounting(self):
        swarm = (SKILLS / 'ambition-swarm/SKILL.md').read_text('utf-8')
        for phrase in ('done predicate', 'partition', 'race', 'gauntlet', 'exploration',
                       'first pass', 'rank all', 'best-of', 'exclusive write scope',
                       'standalone brief', 'PASS', 'ISSUES', 'BLOCKED',
                       'does not count as a pass', 'one consolidated report'):
            self.assertIn(phrase, swarm)
        entry = (SKILLS / 'ambition/SKILL.md').read_text('utf-8')
        self.assertIn('[/ambition-swarm](../ambition-swarm/SKILL.md)', entry)

    def test_swarm_skill_is_routed_with_dedicated_cases(self):
        definitions = json.loads((ROOT / 'evals/baselines.json').read_text('utf-8'))
        self.assertEqual(definitions['skills']['ambition-swarm']['cases'], ['swarm', 'swarm-race'])
        self.assertIn('ambition-swarm', definitions['shared']['ambition/references/contract.md'])
        router = ROOT / 'evals/router.json'
        if router.exists():
            cases = {name for name, *_ in json.loads(router.read_text('utf-8'))}
            self.assertTrue({'swarm', 'swarm-race'} <= cases)

    def test_router_reaches_all_public_skills(self):
        self.assertTrue(ENTRY.is_file(), f'missing /ambition: {ENTRY}')
        routes = set(re.findall(r'\[/(ambition-[a-z-]+)\]\(\.\./\1/SKILL.md\)', ENTRY.read_text('utf-8')))
        self.assertIn('ambition-reframe', routes)
        self.assertIn('ambition-closeout', routes)
        self.assertEqual(routes, {p.parent.name for p in SKILLS.glob('ambition-*/SKILL.md')})
        for name in routes | {'ambition'}:
            text = (SKILLS / name / 'SKILL.md').read_text('utf-8')
            header, body = text.removeprefix('---\n').split('\n---\n', 1)
            self.assertIn(f'name: {name}', header.splitlines())
            self.assertRegex(header, r'(?m)^description: \S.+')
            self.assertNotIn('disable-model-invocation: true', header)
            self.assertTrue(body.strip())


class ProtocolEvolution(unittest.TestCase):
    """The protocol-evolution rules stay executable in the shipped sources."""
    MEDICAL = re.compile(
        r'\b(cancer\w*|tumou?r\w*|apopto\w*|immun\w*|metasta\w*|oncogen\w*|malignan\w*|'
        r'leukemi\w*|neoplas\w*|carcinog\w*|sarcoma\w*|organism\w*|pathogen\w*|toxin\w*|virus\w*)\b'
        r'|\u80bf\u7624|\u764c|\u51cb\u4ea1|\u514d\u75ab|\u75c5\u539f|\u75c5\u6bd2|\u6bd2\u7d20',
        re.I)

    def scan_paths(self):
        return tuple(sorted(SKILLS.rglob('*.md'))) + (
            ROOT / 'README.md', ROOT / 'README.zh-CN.md', ROOT / 'evals/routes.md')

    def read(self, *parts):
        return SKILLS.joinpath(*parts).read_text('utf-8')

    def test_skill_sources_use_no_medical_terms(self):
        for path in self.scan_paths():
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertIsNone(self.MEDICAL.search(path.read_text('utf-8')))

    def test_shared_core_rules_are_documented(self):
        contract = self.read('ambition/references/contract.md')
        for phrase in ('Shared core vs local rules', 'high-blast-radius', 'Split rather than overload',
                       'Neutral changes first', 'Independent checks', 'One evidence gate at every level',
                       'stripped context, rough transcript, a changed constraint'):
            self.assertIn(phrase, contract)
        self.assertIn('behavior-preserving refactor as a neutral change',
                      self.read('ambition-build/SKILL.md'))

    def test_guardrails_have_veto_ownership_and_whole_suite_fitness(self):
        index = self.read('ambition/references/index.md')
        p18 = next(line for line in index.splitlines() if line.startswith('| P18 |'))
        optimize = self.read('ambition-optimize/SKILL.md')
        for phrase in ('one-vote veto', 'verify owns the guardrail check', 'whole-suite fitness'):
            self.assertIn(phrase, p18)
            self.assertIn(phrase, optimize)

    def test_verify_measures_detection_strength_and_stress(self):
        verify = self.read('ambition-verify/SKILL.md')
        for phrase in ('verify owns the guardrail check and its verdict', 'whole-suite fitness',
                       'mutation campaign', 'kill rate', 'structurally different second check',
                       'under stress'):
            self.assertIn(phrase, verify)

    def test_optimize_keeps_a_behavior_descriptor_archive(self):
        optimize = self.read('ambition-optimize/SKILL.md')
        for phrase in ('archive keyed by behavior descriptors', 'empty cells',
                       'version each case was written against'):
            self.assertIn(phrase, optimize)
        self.assertIn('version each case was written against', self.read('ambition-maintain/SKILL.md'))

    def test_levels_are_an_exploration_threshold_not_an_evidence_gate(self):
        router = self.read('ambition/SKILL.md')
        setup = self.read('ambition-setup/SKILL.md')
        for text in (router, setup):
            self.assertIn('exploration threshold', text)
            self.assertIn('same evidence gate', text)
        self.assertIn('invariant under paraphrase', router)

    def test_router_evals_pair_paraphrase_with_constraint_flip(self):
        routes = (ROOT / 'evals/routes.md').read_text('utf-8')
        rows = {}
        for line in routes.splitlines():
            cells = [cell.strip() for cell in line.split('|')]
            if len(cells) > 4 and cells[1]:
                rows[cells[1]] = cells
        pairs = {
            'Terse baseline': ('terse-fix', 'fix', 'repair'),
            'Paraphrase (same owner)': ('paraphrase-fix', 'fix', 'repair'),
            'Constraint flip (different owner)': ('constraint-flip', 'verify', 'review'),
        }
        for label, (_, owner, _) in pairs.items():
            self.assertEqual(rows[label][3], owner)
        self.assertIn('must not change the first owner', routes)
        self.assertIn('must change the owner or the stopping point', routes)
        router_file = ROOT / 'evals/router.json'
        if router_file.exists():
            # routes.md ships in the offline kit; router.json stays repo-only.
            router = {name: (prompts, goals) for name, prompts, goals in
                      json.loads(router_file.read_text('utf-8'))}
            for label, (case, owner, stop) in pairs.items():
                with self.subTest(row=label):
                    self.assertEqual(rows[label][2], router[case][0][0])
                    self.assertEqual(router[case][1], [f'{owner}:{stop}'])


class Distribution(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.target = Path(folder.name) / 'Café project with spaces'
        self.target.mkdir()
        self.root = self.target / '.claude/skills'

    def cli(self, action, success=True):
        result = subprocess.run([sys.executable, '-B', ROOT / 'kit.py', action, self.target],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stdout if success else result.stderr

    def test_manifest_rejects_incomplete_or_unrelated_entries(self):
        from kit import parse_manifest
        valid = (ROOT / 'SHA256SUMS').read_text('utf-8')
        row = valid.splitlines()[0]
        changed = valid.replace('ambition/SKILL.md', '../notes.md')
        duplicate = valid.replace('ambition-reframe/SKILL.md', 'ambition/SKILL.md')
        for raw in ('', row, valid + row, changed, duplicate, '!' + valid[1:],
                    valid.replace('ambition/SKILL.md', 'ambition/local-notes.md')):
            with self.subTest(suffix=raw[-25:]), self.assertRaises(ValueError):
                parse_manifest(raw)

    def test_redirected_project_skills_are_refused(self):
        outside = self.target.parent / 'shared'
        outside.mkdir()
        (self.target / '.claude').symlink_to(outside, target_is_directory=True)
        self.cli('install', False)
        self.assertEqual([], list(outside.iterdir()))

    def test_collision_stops_before_any_write(self):
        other = self.root / 'ambition-verify/SKILL.md'
        other.parent.mkdir(parents=True)
        other.write_text('team version', 'utf-8')
        self.cli('install', False)
        self.assertEqual('team version', other.read_text('utf-8'))
        self.assertEqual([other], list(self.root.rglob('*.md')))

    def test_checksums_are_reproducible(self):
        printed = subprocess.check_output([sys.executable, '-B', ROOT / 'pack.py', '--checksums'])
        self.assertEqual(printed.decode().splitlines(), (ROOT / 'SHA256SUMS').read_text().splitlines())

    def test_check_is_read_only(self):
        self.cli('check', False)
        self.assertFalse((self.target / '.claude').exists())
        self.cli('install')
        local = self.root / 'ambition/SKILL.md'
        local.write_text('team edit', 'utf-8')
        self.cli('check', False)
        self.assertEqual('team edit', local.read_text('utf-8'))

    def unpack_team_archive(self):
        import zipfile
        archive = self.target / 'kit.zip'
        subprocess.run([sys.executable, '-B', ROOT / 'pack.py', archive], check=True,
                       capture_output=True, timeout=10)
        with zipfile.ZipFile(archive) as bundle:
            self.assertTrue(all(name.startswith('ambition-kit/') for name in bundle.namelist()))
            bundle.extractall(self.target)
        return self.target / 'ambition-kit'

    def test_paired_outcomes_ship_with_their_rubric(self):
        kit = self.unpack_team_archive()
        cases = json.loads((kit / 'evals/outcomes.json').read_text('utf-8'))
        self.assertTrue((kit / 'evals/OUTCOMES.md').read_text('utf-8').strip())
        self.assertEqual({case['kind'] for case in cases}, {'lift', 'closeout', 'ambition'})
        self.assertEqual(len(cases), len({case['id'] for case in cases}))
        for case in cases:
            with self.subTest(case=case['id']):
                self.assertTrue(case['prompt'].strip() and case['setup'].strip())
                self.assertIsInstance(case['checks'], list)
                self.assertTrue(case['checks'] and all(check.strip() for check in case['checks']))

    def test_packaged_behavior_cases_cover_the_installed_suite(self):
        kit = self.unpack_team_archive()
        cases = json.loads((kit / 'evals/evals.json').read_text('utf-8'))['evals']
        self.assertEqual(len(cases), len({case['id'] for case in cases}))
        skills = {path.parent.name for path in (kit / 'skills').glob('*/SKILL.md')}
        self.assertEqual({case.get('owner') for case in cases}, skills)
        for case in cases:
            with self.subTest(case=case['id']):
                self.assertTrue(case['prompt'].strip())
                self.assertTrue(case['expected_output'].strip())
                self.assertTrue(case['assertions'] and all(s.strip() for s in case['assertions']))
                for name in case['files']:
                    fixture = (kit / 'evals' / name).resolve()
                    self.assertTrue(fixture.is_relative_to((kit / 'evals/fixture').resolve()))
                    self.assertTrue(fixture.is_file(), name)

    def test_english_guide_offers_the_chinese_switch(self):
        kit = self.unpack_team_archive()
        english = (kit / 'README.md').read_text('utf-8')
        self.assertIn('[\u4e2d\u6587](README.zh-CN.md)', english.splitlines()[2])

    def test_only_the_localized_guide_contains_han_text(self):
        kit = self.unpack_team_archive()
        han = re.compile(r'[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]')
        switch = '[\u4e2d\u6587](README.zh-CN.md)'
        matches = set()
        for path in kit.rglob('*'):
            if not path.is_file() or path.suffix == '.png':
                continue
            text = path.read_text('utf-8')
            if path == kit / 'README.md':
                text = text.replace(switch, '', 1)
            if han.search(text):
                matches.add(path.relative_to(kit).as_posix())
        self.assertEqual(matches, {'README.zh-CN.md'})

    def test_license_survives_packaging_and_installation(self):
        kit = self.unpack_team_archive()
        notice = kit / 'LICENSE'
        self.assertTrue(notice.is_file(), 'Missing LICENSE in the offline kit')
        self.assertEqual(notice.read_bytes(), (ROOT / 'LICENSE').read_bytes())
        self.assertIn('LicenseRef-MITNA-1.0', notice.read_text('utf-8'))
        subprocess.run([sys.executable, '-I', kit / 'kit.py', 'install', self.target],
                       check=True, capture_output=True, timeout=10)
        for skill in (kit / 'skills').glob('*/SKILL.md'):
            with self.subTest(skill=skill.parent.name):
                installed = self.root / skill.parent.name / 'LICENSE'
                self.assertTrue(installed.is_file(), f'Missing license for {skill.parent.name}')
                self.assertEqual(installed.read_bytes(), notice.read_bytes())

    def test_online_preview_uses_the_release_asset_and_keeps_an_offline_link(self):
        asset = 'https://github.com/taliove/ambition-skills/releases/download/v0.1.0-preview.2/pelicans.png'
        for guide in ('README.md', 'README.zh-CN.md'):
            text = (ROOT / guide).read_text('utf-8')
            if (ROOT / 'evals/baseline.py').exists():
                self.assertIn(asset, re.findall(r'!\[[^\]]+\]\(([^)]+)\)', text))
            self.assertRegex(text, r'(?<!!)\[[^\]]+\]\(evals/preview-2/pelicans\.png\)')
        kit = self.unpack_team_archive()
        for guide in ('README.md', 'README.zh-CN.md'):
            self.assertNotIn(asset, (kit / guide).read_text('utf-8'))

    def test_online_baseline_uses_the_release_asset_and_keeps_an_offline_link(self):
        pattern = (r'!\[[^\]]+\]\(https://github\.com/taliove/ambition-skills/'
                   r'releases/download/([^/)]+)/pelicans\.png\)')
        for guide in ('README.md', 'README.zh-CN.md'):
            text = (ROOT / guide).read_text('utf-8')
            if (ROOT / 'evals/baseline.py').exists():
                block = text.partition('<!-- baseline:start -->')[2].partition('<!-- baseline:end -->')[0]
                match = re.search(pattern, block)
                self.assertIsNotNone(match, f'{guide}: baseline panel is not served from a release asset')
                self.assertIn(f'blob/{match.group(1)}/evals/latest/report.json', block)
                self.assertNotIn('](evals/latest/pelicans.png)', block)
        kit = self.unpack_team_archive()
        for guide in ('README.md', 'README.zh-CN.md'):
            text = (kit / guide).read_text('utf-8')
            block = text.partition('<!-- baseline:start -->')[2].partition('<!-- baseline:end -->')[0]
            self.assertNotIn('/releases/download/', block)
            self.assertRegex(block, r'!\[[^\]]+\]\(evals/latest/pelicans\.png\)')
        self.assertTrue((kit / 'evals/latest/pelicans.png').is_file())

    def test_both_guides_embed_the_packaged_png_and_link_the_svg(self):
        import struct
        kit = self.unpack_team_archive()
        for guide in ('README.md', 'README.zh-CN.md'):
            text = (kit / guide).read_text('utf-8')
            self.assertRegex(text, r'!\[[^\]]+\]\(evals/preview-2/pelicans\.png\)')
            self.assertRegex(text, r'(?<!!)\[[^\]]+\]\(evals/preview-2/pelicans\.svg\)')
        preview = (kit / 'evals/preview-2/pelicans.png').read_bytes()
        self.assertEqual(preview[:8], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(struct.unpack('>II', preview[16:24]), (1680, 2160))
        self.assertTrue(preview.endswith(b'\x00\x00\x00\x00IEND\xaeB`\x82'))

    def test_pelican_round_is_shared_and_replayable(self):
        kit = self.unpack_team_archive()
        command = [sys.executable, '-I', str(kit / 'evals/pelican.py')]
        generated = json.loads(subprocess.check_output(command))
        replay = subprocess.check_output([*command, '--seed', str(generated['seed'])])
        self.assertEqual(json.loads(replay), generated)
        self.assertEqual(generated['models'], ['A', 'B', 'C', 'D'])
        prompts = generated['prompts']
        self.assertEqual(set(prompts), {'off', 'on'})
        self.assertEqual(prompts['on'], '/ambition ' + prompts['off'])
        for detail in ('pelican riding a bicycle', generated['item'], generated['decoration'],
                       'pelican.svg', '800 by 600', 'rsvg-convert'):
            self.assertTrue(detail)
            self.assertIn(detail, prompts['off'])

    def test_published_comparison_matches_the_packaged_artifacts(self):
        import hashlib
        import xml.etree.ElementTree as ET
        kit = self.unpack_team_archive()
        comparison = kit / 'evals/preview-2'
        self.assertTrue((comparison / 'runs.json').is_file(), 'Missing comparison evidence')
        rows = json.loads((comparison / 'runs.json').read_text('utf-8'))
        cases = {(row['model'], row['case'], row['round'], row['arm']) for row in rows}
        self.assertTrue(rows, 'Empty comparison evidence')
        self.assertEqual(len(cases), len(rows))
        panel = ET.parse(comparison / 'pelicans.svg').getroot()
        self.assertEqual(len(panel.findall('{http://www.w3.org/2000/svg}svg')), 6)
        self.assertEqual({arm for *_, arm in cases}, {'off', 'on'})
        for model, task, run, _ in cases:
            self.assertIn((model, task, run, 'on'), cases)
            self.assertIn((model, task, run, 'off'), cases)
        for row in rows:
            if row.get('svg'):
                path = comparison / row['svg']
                self.assertTrue(path.resolve().is_relative_to(comparison.resolve()))
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row['sha256'])
                self.assertEqual(ET.parse(path).getroot().tag, '{http://www.w3.org/2000/svg}svg')

    def test_team_archive_includes_both_guides_and_their_local_links(self):
        kit = self.unpack_team_archive()
        guides = (kit / 'README.md', kit / 'README.zh-CN.md')
        for guide, translation in (guides, guides[::-1]):
            text = guide.read_text('utf-8')
            links = re.findall(r'\]\(([^)]+)\)', text)
            self.assertIn(translation.name, links)
            for link in links:
                if link.startswith('https://'):
                    continue
                path, _, fragment = link.partition('#')
                target = (guide.parent / path if path else guide).resolve()
                self.assertTrue(target.is_relative_to(kit.resolve()), link)
                self.assertTrue(target.exists(), f'{guide.name}: missing {link}')
                if fragment:
                    headings = re.findall(r'^#{1,6} +(.+)$', target.read_text('utf-8'), re.M)
                    anchors = {re.sub(r'[^\w -]', '', h.lower()).strip().replace(' ', '-')
                               for h in headings}
                    self.assertIn(fragment, anchors, f'{guide.name}: missing {link}')

    def test_incomplete_bundle_never_uses_parent_installation(self):
        kit = self.unpack_team_archive()
        self.root.parent.mkdir()
        (kit / 'skills').rename(self.root)
        self.cli('check')
        empty = self.target / 'empty'
        empty.mkdir()
        output = self.target / 'repacked.zip'
        for command in (('kit.py', 'install', empty), ('kit.py', 'check', self.target),
                        ('pack.py', '--checksums'), ('pack.py', output),
                        ('test_kit.py', 'Navigation.test_router_reaches_all_public_skills')):
            with self.subTest(command=command):
                result = subprocess.run([sys.executable, '-B', *command], cwd=kit,
                                        capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertIn('skills', result.stderr)
                self.assertEqual(result.stdout, '')
        self.assertFalse((empty / '.claude').exists())
        self.assertFalse(output.exists())

    def test_team_archive_roundtrip(self):
        standalone = self.unpack_team_archive() / 'kit.py'
        subprocess.run([sys.executable, '-I', standalone, 'install', self.target], check=True,
                       capture_output=True, timeout=10)
        self.cli('check')
        (standalone.parent / 'skills/ambition/SKILL.md').write_text('changed', 'utf-8')
        result = subprocess.run([sys.executable, '-I', standalone, 'check', self.target],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 1)
        self.assertIn('Source checksum mismatch', result.stderr)

    def test_install_and_check(self):
        self.cli('install')
        self.cli('install')
        self.cli('check')
        for file in SKILLS.glob('ambition*/**/*.md'):
            self.assertEqual(file.read_bytes(), (self.root / file.relative_to(SKILLS)).read_bytes())


if __name__ == '__main__':
    unittest.main()
