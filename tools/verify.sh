#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
cargo fmt --all --check
cargo clippy --workspace --all-targets --locked -- -D warnings
cargo test --workspace --locked
cargo build --workspace --locked
python3 -m unittest test_design.Repair.test_exhaustion
python3 harness/check.py
python3 -I .agents/skills/icm-architect/scripts/links.py . --skip target
python3 tools/trace.py
python3 tools/sbom.py | cmp - evidence/sbom.cdx.json
python3 tools/check_policy.py
