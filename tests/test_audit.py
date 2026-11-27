import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from ror_validation_claim_audit.audit import audit, claims, evidence, prose
from ror_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        for phrase in ('ror', 'research organization registry id', 'research organization registry', 'ror.org', 'identifier', 'digits', 'prefix', 'suffix'):
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, False))
        self.assertEqual(claims("doesn't validate-ror"), (False, True))
        self.assertEqual(claims('documented ror validation claim false'), (True, False))
        self.assertEqual(claims('ror validation claim audit'), (True, False))
        self.assertEqual(claims('documented no ror validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate ror\n```\n~~~\nno ror validation\n~~~')), (False, False))
        self.assertEqual(claims(prose('`validate ror`')), (True, False))

    def test_routes(self):
        for source in ('import idutils\nidutils.is_ror(x)', 'import idutils as iu\niu.is_ror(x)', 'from idutils import is_ror\nis_ror(x)', 'from idutils import is_ror as check\ncheck(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for name in GENERIC:
            for source in ('x.' + name + '(v)', 'from package import ' + name + ' as f\nf(v)', 'x = thing()\nx.' + name + '(v)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))

    def test_not_evidence(self):
        cases = ['import idutils', 'is_ror(x)', 'x.is_ror(x)', 'validate_ror(x)', 'from idutils import *\nis_ror(x)', 'import idutils.is_ror\nidutils.is_ror(x)', 'idutils.is_ror(x)', 'import idutils\nidutils = 1\nidutils.is_ror(x)', 'import idutils as iu\nwith x as iu: pass\niu.is_ror(x)', 'from idutils import is_ror\ndef is_ror(x): pass\nis_ror(x)', 'def validate_ror(x): pass\nx.validate_ror(x)', 'import idutils\nidutils.normalize_ror(x)', 'import idutils\nidutils.to_url(x, "ror")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.ror_regexp.match(x)', 'import idutils\nidutils.ror_regexp.search(x)', 'import validators\nvalidators.ror(x)', 'import stdnum\nstdnum.ror(x)', 'import pyror\npyror.lookup(x)', 'import scholid\nscholid.checksum(x)', 'import re\nre.match("ror", x)', 'len(x) == 9', 'x.isdigit()', 'x.startswith("ror.org/")', 'registry.lookup(x)', '"validate ror"', '# validate ror', 'import subprocess\nsubprocess.run(["checker"])', 'def broken(']
        for name in ('handle doi ark urn orcid isni istc cstr openalex viaf wikidata gnd hal swh rrid pmid pmcid arxiv ean email url').split(): cases.append('import idutils\nidutils.is_' + name + '(x)')
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); doc = root / 'README.md'; doc.write_text('validate ror')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir(); (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_ror(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_ror(x)')
            self.assertFalse(audit(root)['findings'])
            doc.write_text('no ror validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink(); self.assertFalse(audit(root)['findings'])

    def test_files_and_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate ror')
            for name in ('fixtures', 'docs', 'examples'):
                (root / name).mkdir(); (root / name / 'x.py').write_text('import idutils\nidutils.is_ror(x)')
            (root / 'a.py').write_text('import idutils'); (root / 'b.py').write_text('idutils.is_ror(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'good.py').write_text('import idutils\nidutils.is_ror(x)')
            (root / 'link.py').symlink_to(root / 'good.py')
            self.assertTrue(audit(root, ['good.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate ror')
            cmd = [sys.executable, '-m', 'ror_validation_claim_audit']
            self.assertEqual(subprocess.run(cmd + ['--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')
            result = subprocess.run(cmd + ['audit', tmp, '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2); self.assertTrue(json.loads(result.stdout)['findings'])
            self.assertEqual(subprocess.run(cmd + ['audit', '/nonexistent'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(cmd + ['audit', '--fail-on', 'HIGH'], capture_output=True).returncode, 1)
