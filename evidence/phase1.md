# Phase 1 verification record

Scope is the development workspace. All examples are synthetic. An AI assistant prepared the source changes and ran these checks. Independent human review is pending.

| Check | Observed locally on Linux |
|---|---|
| Rust 1.90.0 | Workspace build, rustfmt and Clippy with warnings denied passed |
| Rust tests | Three geometry tests and one desktop editing test passed |
| NVRTC 12.9.86 | The separate compile_section test compiled the CUDA source to PTX |
| AI boundary | Real dsh CLI, one loopback fixture request, JSON round trip passed. Invalid model responses exhausted the retry budget |
| Context | ICM link check and 21 trace record paths passed |
| Dependency inventory | 1,077 unique third-party components from three lockfiles |
| Workflow | Local actionlint validation passed. See GitHub Actions for hosted results |

The original npm audit reported 15 moderate and six high findings including transitive dependents. Four overrides for MCP client/server, fflate and tar brought the [npm report](npm-audit.json) to zero. The fixture passed with a clean installation. The tar major version override needs compatibility review before enabling further plugins. The PyPI advisory endpoint returned 503 during local verification. The Python audit then passed with the OSV service. Hosted Rust and Python checks remain release gates.

## Benchmark protocol

On an authorized A5000 checkout run `cargo build --release --locked -p datum-forge` and `python3 tools/benchmark.py`. Preserve the revision, driver, ten raw measurements and median. This measures one full CLI invocation per sample with NVRTC and file I/O after one warmup. No GPU timings are claimed.

No trained model, interactive display, PLM service, protected data or GPU rental was used. See [release criteria](../SECURITY.md).

OSV batch query of 318 external Cargo lock entries returned two maintenance advisories. Track replacement of paste (RUSTSEC-2024-0436) and ttf-parser (RUSTSEC-2026-0192) through upstream dependency upgrades. These remain open.
