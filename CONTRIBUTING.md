# Contributing

Use a dedicated branch and a synthetic reproducer. Pick an ID from [product requirements](docs/trace.csv) or [selected security requirements](docs/security.csv). For pending entries the evidence path describes the planned check. A resolved path alone cannot establish implementation or compliance.

## Development loop

Use Linux, rustup, Python 3.11 and Node 24. Install the harness with `npm ci --ignore-scripts --prefix harness`. Run `bash tools/verify.sh`. Run the separate NVRTC check in the [workflow](.github/workflows/test.yml) with the CUDA 12 compiler library installed. Run `bash smoke.sh` only on the designated A5000. Never use production credentials or enterprise designs.

Keep dimensions in mm, masses in g and coordinates explicit. Follow rustfmt, deny Clippy warnings, document unsafe buffer lifetime and bounds, and test rejected input as well as success. Model responses are data. Keep CUDA mandatory for exports. Review transitive overrides after every dsh change.

## Review and delivery

List changed IDs, rationale, test commands, results and remaining risks. Disclose AI assistance and which checks a human independently reviewed. Do not attach real prompts or secrets. Ask a maintainer to review changes to policy or dependencies. Regenerate the inventory after lock changes with `python3 tools/sbom.py > evidence/sbom.cdx.json`. It covers lockfile components including optional packages, excluding OS libraries and drivers. Refresh Python pins on Linux with `uv pip compile requirements.in --python-version 3.11 -o requirements.txt`.

Version tags matching v* produce a candidate artifact after checks. Signing, review and public promotion remain separate. Follow [release gates](SECURITY.md). Keep vulnerability reports out of public issues until private reporting is enabled.
