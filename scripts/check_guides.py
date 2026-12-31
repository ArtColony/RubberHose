"""Runs every whole PostScript example (one that starts with %!PS) in skills/ and docs/, and checks that links lead somewhere."""
import pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).resolve().parent.parent
pages = [root / "README.md", *root.glob("skills/**/*.md"), *root.glob("docs/*.md")]
jobs, bad = [], []
for page in pages:
    text = page.read_text()
    jobs += [(page, s) for s in re.findall(r"```(?:postscript|ps)\n(%!PS.*?)```", text, re.S)]
    for link in re.findall(r"\]\(([^)#:]+)(?:#[^)]*)?\)", text):
        if not (page.parent / link).exists():
            bad.append(f"{page.relative_to(root)}: no file {link}")

def run(job):
    page, source = job
    if "(lib/ink.ps) run" not in source:  # a model file: its caller loads the library
        source = "%!PS\n" + "".join(f"(lib/{n}.ps) run\n" for n in ("ink", "parts", "rig")) + source
    tool = ["psanim", "check", "-"] if ">> animation" in source else ["pscat", "--headless", "-"]
    r = subprocess.run([root / ".tools/bin" / tool[0], *tool[1:]], input=source, text=True, capture_output=True, cwd=root)
    out = r.stdout + r.stderr
    return f"{page.relative_to(root)}: {out[:400]}" if r.returncode or "%%[ Error" in out else None

with ThreadPoolExecutor(4) as pool:
    bad += filter(None, pool.map(run, jobs))
print("\n".join(bad) if bad else f"guides: ok ({len(jobs)} examples)")
sys.exit(bool(bad))
