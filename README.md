# Datum Forge

Can a model lighten a plate without moving its mounting holes?

![Top view with four orange mounting holes and two teal cutouts](examples/demo/plate.svg)

The illustration and trace are analytical reference fixtures, without GPU measurements. The scripted demo tries a cutout near a fixed mount. Rust rejects it. The second proposal removes **26.49%** of the original drilled plate's mass, leaving **112.97 g** at an assumed density of 2.70 g/cm³. [Inspect the two attempts](examples/demo/trace.json) or [open the model](examples/demo/plate.scad).

## Run on NVIDIA hardware

Use an NVIDIA RTX A5000, Linux, CUDA 12 devel image with NVRTC, Rust 1.90.0 and Python 3.11+. Run from the repository root.

```sh
cargo build --locked
cargo test --locked
python3 -m unittest
python3 design.py --out first-run
```

Use a fresh output directory for each run. The replay uses hand-written fixtures. It measures validator behavior, not model success.

## From a phone

In Runpod choose an RTX A5000 and a CUDA 12 development template with JupyterLab. Upload the archive, extract it and open the project in a JupyterLab terminal. Run nvidia-smi and check that libnvrtc.so.12 is available. Install Rust if missing via https://rustup.rs. Run `bash smoke.sh` to build and test. View plate.svg inside the new run directory in JupyterLab. Only use the optional interface below with private authenticated forwarding.

```sh
python3 -m pip install -r requirements.txt
python3 -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

Open the private forwarded URL. On a rental without authenticated forwarding, use the CLI in a private terminal and open the SVG in the file browser. Never expose the model endpoint publicly.

## Live generation

Install Node.js 24 and the pinned [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) dependency. Run Ollama on the same machine with a locally installed non-DeepSeek model, for example a Qwen model. The CLI and prototype UI share this path. The scripted replay remains independent.

```sh
npm ci --ignore-scripts --prefix harness
python3 harness/check.py
```

See [the harness boundary and test limits](harness/README.md). Replace MODEL with its installed tag.

```sh
python3 design.py --model MODEL --brief "Try three evenly spaced holes in a row" --out trial-01
```

Python launches a separate headless dsh process with the brief and constraints. The harness requests a proposal from the local model. Rust accepts only JSON arrays of hole coordinates and radii in millimeters under the holes key. The model never supplies executable CAD code. On rejection the model receives the error and has up to two retries. The CLI saves proposals and errors even if all three fail. Review traces before sharing.

## Scope and evaluation

The fixed plate measures 120 × 80 × 6 mm. The four mounting holes, 4 mm minimum gaps, 2–25 mm radii, 12-cutout cap and 20% minimum reduction are enforced in Rust. Free-text preferences such as symmetry require separate review. Mass uses ideal cylinders. OpenSCAD approximates circles with 128 segments. No stress, load or fabrication approval is implied.

Rust launches a CUDA C++ kernel through cudarc and NVRTC. The GPU subtracts the holes from 3.84 million cells and produces section.pgm. Rust compares raster mass against analytic mass before releasing exports. The 0.25 g threshold is a demo guard, not a certified tolerance. There is no CPU fallback. GPU execution and live inference still need hardware validation. This simple plate is a correctness exercise, with no speedup claim. For model evaluation, freeze a set of briefs, record model digests, compare first-pass and repaired acceptance rates, and score brief adherence separately. No live-model benchmark is claimed.

## Contributing

Include a failing input, expected behavior and a regression test with geometry changes. Keep scripted results separate from real model traces. MIT licensed.

## Security

Use only public or synthetic test data. See [security requirements and release gates](SECURITY.md).

Follow the [NIST SP 800-218 secure development and release checklist](SECURITY.md#secure-development-and-release-checklist) for contributions and releases.

## Phase 1 developer workspace

Start with [contributor setup](CONTRIBUTING.md) and the [context map](AGENTS.md). The default Cargo command builds the CUDA CLI and shared validation library. Use `cargo run --locked -p datum-desktop` on a graphical Linux workstation for the native egui/wgpu editor. Adjust radius and offset to inspect the 2D plate. Copy valid JSON to the clipboard for the CLI. The editor does not produce verified exports. Streamlit remains a separate development client.

See [verification notes](evidence/phase1.md), [decision records](docs/decisions/index.md) and [security coverage](docs/security.csv). This prototype was developed with AI assistance. It is unsuitable for production engineering or controlled data.
