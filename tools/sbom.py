"""Generate a deterministic CycloneDX component inventory from three locks."""
import json
import re
import tomllib
from urllib.parse import quote
from pathlib import Path
components = {}
def add(kind, name, version):
    ref = f"pkg:{kind}/{quote(name)}@{quote(version)}"
    components[ref] = dict(type="library", name=name, version=version, purl=ref)
for item in tomllib.loads(Path("Cargo.lock").read_text())["package"]:
    if "source" in item:
        add("cargo", item["name"], item["version"])
for path,item in json.loads(Path("harness/package-lock.json").read_text())["packages"].items():
    if path:
        add("npm", item.get("name",path.split("node_modules/")[-1]), item["version"])
for line in Path("requirements.txt").read_text().splitlines():
    if line.strip() and not line.strip().startswith("#"):
        match = re.fullmatch(r"([\w.-]+)==([\w.+-]+)",line.strip())
        if not match:
            raise ValueError(line)
        add("pypi", *match.groups())
print(json.dumps(dict(bomFormat="CycloneDX",specVersion="1.5",version=1,
    components=[components[k] for k in sorted(components)]),indent=2))
