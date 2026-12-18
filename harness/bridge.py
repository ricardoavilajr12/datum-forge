"""One dsh process per proposal. Only synthetic development prompts."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DISABLE = """llm-deepseek llm-deepseek-account agent-instructions session-title-llm
tool-bash tool-pwsh tool-fs tool-fs-search tool-subagent tool-subagent-control
tool-subagent-fork tool-agent-team tool-skill tool-web tool-workflow tool-jobs
tool-plugin-manager web-search-deepseek web-deepseek-api""".split()


def propose(messages, model, port=11434):
    if not model or not 0 < port < 65536:
        raise ValueError("Missing local model or invalid port")
    entries = [
        {"id": "agent-default-model", "config": {"provider": "forge-local", "model": model}},
        {"id": "llm-pi-ai", "config": {"providers": {"forge-local": {
            "apiKeyEnv": "FORGE_LOCAL_KEY", "api": "openai-completions",
            "baseURL": f"http://127.0.0.1:{port}/v1", "models": [{"id": model}]
        }}}},
        *({"id": name, "disabled": True} for name in DISABLE)
    ]
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        patch = root / "profile.yml"
        patch.write_text(json.dumps(entries))
        work = root / "work"
        work.mkdir()
        env = dict(PATH=os.environ["PATH"], HOME=tmp, DSH_HOME=str(root / "dsh"),
                   FORGE_LOCAL_KEY="local-placeholder")
        command = [HERE / "node_modules/.bin/dsh", "--profile", "headless",
                   "--patch", patch, "--permission-mode", "read-only",
                   "--approval-policy", "never", "-"]
        run = subprocess.run(command, cwd=work, env=env, capture_output=True,
                             text=True, timeout=90, input="Return only the requested JSON. "
                             "Use no tools. Design conversation:\n" + json.dumps(messages))
        if run.returncode:
            raise RuntimeError(run.stderr[-800:])
        return run.stdout.strip()
