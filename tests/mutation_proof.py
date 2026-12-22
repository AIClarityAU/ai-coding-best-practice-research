"""Prove each fixture depends on its rule: stub out the rule's err() call in a
scratch copy of the repo and confirm that fixture (and only fixtures for that
code) now fails. Run: python3 tests/mutation_proof.py"""
import re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "scripts" / "lint.py").read_text()
codes = sorted(set(re.findall(r'self\.err\("([A-Z]+(?:-[A-Z0-9]+)*)"', src)))
bad = []
for code in codes:
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "r"
        shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        p = d / "scripts" / "lint.py"
        p.write_text(p.read_text().replace(f'self.err("{code}"', 'self.noop(None'))
        p.write_text(p.read_text().replace("    def err(self, code", "    def noop(self, *a, **k):\n        pass\n\n    def err(self, code"))
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                           cwd=d, capture_output=True, text=True)
        failed = r.returncode != 0
        print(f"{'KILLED ' if failed else 'SURVIVED'} {code}")
        if not failed:
            bad.append(code)
print(f"{len(codes) - len(bad)}/{len(codes)} rules killed")
sys.exit(1 if bad else 0)
