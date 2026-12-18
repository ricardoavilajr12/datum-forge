# Implementation map

| Change | Read first | Invariant |
|---|---|---|
| Geometry | [validation](../crates/geometry/src/lib.rs) | Four fixed mounting holes, dimensions in mm and mass in grams |
| GPU | [launch](../src/gpu.rs) and [kernel](../src/plate.cu) | Buffer lengths match thread bounds. Never export failed output |
| UI | [desktop](../apps/desktop/src/main.rs) | Preview distinguishes analytic estimates from verified values |
| AI | [bridge](../harness/bridge.py) and [retry loop](../design.py) | Model output is untrusted data |
| Release | [workflow](../.github/workflows/test.yml) | No release artifact after a failed gate |

Include a regression test for each behavior change. Pass the diff and expected results to [verification](03-check.md).
