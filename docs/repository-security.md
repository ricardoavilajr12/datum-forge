# Repository security policy

Scope is the public Datum Forge repository. The repository owner maintains these controls and reviews exceptions. Only public and synthetic data belong in commits, logs, AI prompts, artifacts and reports.

## Identity and changes

Use individual accounts with MFA, preferably passkeys or security keys. Grant minimum access, review collaborators and installed integrations quarterly, and revoke access on departure. Do not share personal access tokens. The owner handles changes to CI, signing and dependency policy. Record the reason, expiry and compensating checks for exceptions in the change record.

Propose changes to main through pull requests. Resolve review conversations and pass verification, dependency review and audits before merge. While there is one maintainer, require no numeric approval count. The owner reviews the diff and any AI-generated code. When a second maintainer joins, require independent review and dismiss stale approvals. Do not force push or delete main. Protect version tags against replacement and deletion. A passing build does not constitute security approval.

## Build and dependency controls

Use standard GitHub-hosted runners. Keep checkout credentials disabled, default workflow permissions read-only, and fork contributions free of secrets. Never run untrusted code on the engineering workstation or a privileged runner. Review workflow changes, publisher identity and pinned commits before approving runs. Require explicit review of license exceptions and new dependencies. The license deny list is an initial review policy for new direct and transitive packages, not a legal determination. Manually check unknown licenses.

Run audits on changes and weekly. Triage security alerts before routine updates. Review compatibility and regenerate the SBOM after dependency changes. Do not merge automated dependency changes without tests. Trace all approved changes to their PR and commit.

## Incidents and release evidence

For active compromise, suspend affected automation, revoke exposed credentials, preserve sanitized timestamps and affected revisions, inspect audit and Actions records, and notify affected parties privately. Rebuild from reviewed source and verify remediation before resuming. Track cause, owner, mitigation and regression tests. Never include secrets in incident logs.

Only tag reviewed commits reachable from main. The tag workflow produces a candidate ZIP, inventory, checksums and GitHub build provenance. Before distributing, run `gh attestation verify source.zip --repo ricardoavilajr12/datum-forge`, verify SHA256SUMS against trusted provenance, and review the source ref, builder and commit. This does not sign desktop binaries. A human must approve release after the [security gates](../SECURITY.md) and A5000 verification.

Monthly, check branch and tag rules, failed scans, outstanding alerts, permissions and audit coverage. Record evidence privately. This policy does not establish NIST compliance.
