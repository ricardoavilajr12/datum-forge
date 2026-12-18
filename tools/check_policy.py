"""Check the conventions of this repo's restricted workflow format."""
from pathlib import Path
import re
import subprocess

files = subprocess.check_output(["git", "ls-files", "-z"],text=True).split("\0")
for name in filter(None,files):
    p=Path(name)
    if p.name in {".env","id_rsa","id_ed25519"} or p.suffix.lower() in {
        ".key",".p12",".pfx",".pem",".kdbx",".tfstate",".dmp",".sqlite"}:
        raise SystemExit(f"Sensitive file type in repository: {name}")
    if not name.startswith(".github/workflows/") or p.suffix not in {".yml",".yaml"}:
        continue
    s=p.read_text()
    if re.search(r"pull_request_target|write-all|self-hosted",s):
        raise SystemExit(f"Unsupported privileged workflow in {name}")
    for line in s.splitlines():
        if re.search(r"\buses\s*:",line) and not re.fullmatch(
            r"\s*(?:-\s+)?uses:\s+actions/[\w-]+@[a-f0-9]{40}\s*(?:#.*)?",line):
            raise SystemExit(f"Review publisher and pin full commit in {name}: {line}")
print("Workflow conventions and tracked file types checked")
