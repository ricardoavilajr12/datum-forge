#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
python3 -c 'import ctypes,sys; assert sys.version_info >= (3,11); ctypes.CDLL("libnvrtc.so.12")'
source "$HOME/.cargo/env" 2>/dev/null || true
cargo build --locked
cargo test --locked -- --include-ignored
python3 -m unittest
python3 design.py --out "run-$(date +%s)"
