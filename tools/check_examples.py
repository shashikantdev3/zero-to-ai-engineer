"""Runs every code file that needs only Python itself, and reports the ones that fail.

    python tools/check_examples.py            all chapters
    python tools/check_examples.py 05-rag     one chapter

Files that import a package (numpy, anthropic, ...) are counted but not run: install
requirements.txt and run them yourself. A file that is meant to stop, or that is only a
fragment of a slide, says so in a "# Note:" line at its top, and is counted apart. A file
that uses a name it never defines, without such a note, counts as failed.
"""
import ast
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ON_PURPOSE = re.compile(r"^# Note:.*(stops|fragment|files that you supply)", re.M)


def needs(path):
    """The outside packages a file imports. Files next to it and the standard library do not count."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module.split(".")[0])
    local = {p.stem for p in path.parent.glob("*.py")}
    return sorted(names - set(sys.stdlib_module_names) - local)


def unknown_names(path):
    """Names a file uses but never defines or imports. A rough check: it does not follow scopes,
    but it finds slide fragments that only define a function which would fail when called."""
    import builtins
    tree = ast.parse(path.read_text(encoding="utf-8"))
    bound, used = set(dir(builtins)) | {"__file__", "__name__"}, set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(node.name)
        elif isinstance(node, ast.arg):
            bound.add(node.arg)
        elif isinstance(node, ast.Name):
            (used if isinstance(node.ctx, ast.Load) else bound).add(node.id)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            bound |= {(a.asname or a.name).split(".")[0] for a in node.names}
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            bound |= set(node.names)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            bound.add(node.name)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            bound.add(node.name)
        elif isinstance(node, ast.MatchMapping) and node.rest:
            bound.add(node.rest)
        elif isinstance(node, ast.TypeVar):
            bound.add(node.name)
    return sorted(used - bound)


def run(path):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
    with tempfile.TemporaryDirectory() as tmp:  # a copy, so files an example writes never land in the repo
        folder = shutil.copytree(path.parent, Path(tmp) / "code")
        try:
            done = subprocess.run([sys.executable, path.name], cwd=folder, capture_output=True, text=True,
                                  encoding="utf-8", errors="replace", timeout=30, env=env, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return "it ran longer than 30 seconds"
    if done.returncode == 0 or ON_PURPOSE.search(path.read_text(encoding="utf-8")[:800]):
        return None
    return (done.stderr.strip().splitlines() or ["no message"])[-1]


def main():
    where = ROOT / sys.argv[1] if len(sys.argv) > 1 else ROOT
    files = sorted(p for p in where.rglob("code/*.py"))
    skipped, failed, ok, noted = Counter(), [], 0, 0
    for path in files:
        missing = needs(path)
        if missing:
            skipped.update(missing)
            continue
        if ON_PURPOSE.search(path.read_text(encoding="utf-8")[:800]):  # a fragment, or it stops on purpose
            noted += 1
            continue
        missing_names = unknown_names(path)
        problem = run(path)
        if not problem and missing_names:
            problem = "uses names it never defines: " + ", ".join(missing_names)
        if problem:
            failed.append((path.relative_to(ROOT), problem))
        else:
            ok += 1
    print(f"{ok} files ran fine, {len(failed)} failed, {noted} are slide fragments or stop on purpose (their note says so), "
          f"{len(files) - ok - noted - len(failed)} need a package and were not run.")
    if skipped:
        print("Packages they need:", ", ".join(f"{name} ({n})" for name, n in skipped.most_common()))
    for path, problem in failed:
        print(f"FAILED {path}: {problem}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
