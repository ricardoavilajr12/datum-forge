# Model routing

This prototype uses the upstream Node.js harness as a separate process. No DeepSeek model account or token is configured. The harness is still a DeepSeek software dependency. The Python bridge generates a temporary headless profile per attempt. It selects the requested model on a local OpenAI-compatible Chat Completions endpoint at 127.0.0.1:11434/v1. Use a locally installed model. No alternative provider is configured for fallback.

The bridge disables direct DeepSeek adapters, session-title generation and selected coding and web tools. It passes a minimal environment and requests read-only operation with approval prompts denied. Each attempt starts fresh. The outer design loop supplies prior errors, limits proposals to three and sends stdout to the Rust validator. Only accepted designs proceed through the required CUDA check. The harness has no PLM credentials or direct CAD API.

Run the commands in the parent README on Linux. The fixture checks a single request to a random loopback port, the model identifier and the JSON response through the pinned CLI. It exercises neither a trained model nor a GPU. The fixture does not monitor unrelated network traffic.

This is a development integration. A temporary directory and a read-only setting cannot isolate untrusted code. Use synthetic data in an isolated environment. Before protected use, independently enforce process and network restrictions, verify destination and model identity, and review dependency and trace handling under SECURITY.md. Maintain the npm lockfile and rerun the fixture after upgrades.
