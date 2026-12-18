"""Bounded model loop. Only Rust can create geometry."""
import argparse
import json
from pathlib import Path
import subprocess
from harness.bridge import propose

RULES = """Return JSON only: {"holes":[[x,y,radius],...]}. Design 1-12 circular through
holes in a 120 x 80 x 6 mm aluminum plate. Origin lower left. Existing mounts
radius 3 at (10,10),(10,70),(110,10),(110,70) are fixed, omit them.
Radius 2-25. Keep 4 mm clear between all rims and from edges.
Remove at least 20 percent of the remaining area (1898 square mm)."""
FIXTURES = ['{"holes":[[12,12,6]]}', '{"holes":[[35,40,20],[85,40,20]]}']


def design(model, brief, folder):
    messages = [dict(role="system", content=RULES), dict(role="user", content=brief)]
    trace = []
    for attempt in range(3 if model else len(FIXTURES)):
        raw = propose(messages, model) if model else FIXTURES[attempt]
        result = subprocess.run([Path("target/debug/datum-forge").resolve()], cwd=folder, input=raw,
                                capture_output=True, text=True, timeout=60)
        trace.append(dict(proposal=raw, exit=result.returncode, feedback=result.stderr.strip()))
        if result.returncode == 0:
            return json.loads(result.stdout), trace
        if result.returncode != 1:
            raise RuntimeError(result.stderr or "Validator failed or exceeded input limit")
        messages.extend([dict(role="assistant", content=raw),
                         dict(role="user", content="Revise the design. " + result.stderr)])
    return None, trace


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model")
    parser.add_argument("--brief", default="Use two equal holes symmetric about x=60.")
    parser.add_argument("--out", default="out")
    args = parser.parse_args()
    folder = Path(args.out)
    folder.mkdir(exist_ok=False)
    part, log = design(args.model, args.brief, folder)
    report = dict(runtime="dsh" if args.model else "fixtures", model=args.model or "scripted replay", brief=args.brief, attempts=log)
    if part:
        for ext in ("scad", "svg"):
            (folder / ("plate." + ext)).write_text(part.pop(ext))
    report["result"] = part
    print(json.dumps(report, indent=2))
    (folder / "trace.json").write_text(json.dumps(report, indent=2))
    raise SystemExit(0 if part else 1)
