# Datum Forge security baseline

## Report a vulnerability privately

[Open a private GitHub security report](https://github.com/ricardoavilajr12/datum-forge/security/advisories/new). Avoid public issues, screenshots containing credentials and proprietary designs. Provide the commit, affected platform, impact and a minimal synthetic reproducer. If credentials may be exposed, revoke them immediately. Deleting the file alone does not revoke access.

The default branch is a development preview. There are no supported production releases. Maintainers aim to acknowledge reports within three working days, prioritize active exposure immediately and coordinate disclosure with the reporter. See [repository security policy](docs/repository-security.md).

**Design requirements • Unverified • Public or synthetic data only**

The current prototype must not handle controlled unclassified information (CUI). This includes the Runpod test environment. The CLI can save prompts, model responses and design details in trace.json. Keep customer data, credentials, exports and traces out of public issues and commits.

## Scope and authority

Use [SP 800-171 Rev. 3](https://doi.org/10.6028/NIST.SP.800-171r3) for the system baseline and [SP 800-171A Rev. 3](https://doi.org/10.6028/NIST.SP.800-171Ar3) for assessment planning. Record the governing contract revision and organization-defined parameters for each deployment. Track differences explicitly. Use [800-175A](https://doi.org/10.6028/NIST.SP.800-175A) for cryptographic policy context and [800-175B Rev. 1](https://doi.org/10.6028/NIST.SP.800-175Br1) for mechanism selection. Verify current algorithm and module status before release.

## Proposed release gates

These project choices support selected requirements. All remain open. Apply the same policy to UI, CLI, AI, MCP and plug-in requests.

| Area and 171r3 reference | Engineering requirement | Evidence to retain |
|---|---|---|
| Access enforcement 03.01.02, least privilege 03.01.05 | Use delegated user identity. Recheck vendor permissions at execution. Require explicit confirmation bound to the exact revision and change before AI writes to PLM. | Deny a read-only user's write and reject stale approvals after a revision change. Verify no vendor mutation. |
| Information flow 03.01.03 | Route network requests through an approved policy gate. Block unknown destinations and unlabeled project exports by default. Treat CAD metadata and retrieved documents as untrusted input. | Insert an instruction to upload a drawing into a mock part record. Capture proof that no outbound upload occurs. |
| MFA 03.05.03 | Integrate enterprise identity and require MFA for protected access. Keep tokens in an OS credential store. | Verify expired sessions cannot access protected files or tools. Inspect logs for tokens. |
| Audit 03.03.02, 03.03.08 | Record actor, tool, resource identifier, time, result and approval reference. Protect logs against modification. Exclude raw prompts, geometry, secrets and vendor payloads from routine logs. | Review sanitized events for allowed and denied operations. Test unauthorized log changes. |
| Data protection 03.13.08, 03.13.10, 03.13.11 | Encrypt transport and storage including autosaves, caches, embeddings and backups. Document key custody, rotation and revocation. Require a validated module in approved mode for the protected profile. | Record module certificate, version, environment and configuration. Test invalid certificates and revoked keys. |
| External services 03.16.03 | Document and authorize each external service and permitted data categories before enabling it. Keep public development separate. | Review data-flow diagram, provider agreements and negative routing tests. |

## Deployment responsibilities

The application team owns policy enforcement, safe defaults and test evidence. The deploying organization owns the system boundary, identity configuration, endpoint protection, physical controls, training, incident response and provider approval. Document shared responsibilities in the system security plan. Assess the full applicable requirement set and resolve gaps before authorizing protected use. Passing these sample tests alone cannot establish compliance.

## Secure development and release checklist

Datum Forge adopts [NIST SP 800-218, SSDF v1.1](https://doi.org/10.6028/NIST.SP.800-218) for software development. Track [v1.2](https://csrc.nist.gov/projects/ssdf/publications) separately while it remains a draft. The following project gates map to selected practices. They are pending verification. Record evidence against the commit and release identifier.

### Prepare the organization (PO)

- [ ] Maintainers assign owners for security review, release signing and vulnerability response. Document trust boundaries for model output, CAD input, CUDA buffers and network connectors. Define rejection criteria before coding. (PO.1, PO.2, PO.4)

### Protect the software (PS)

- [ ] Restrict repository and CI permissions. Keep signing keys and deployment credentials out of untrusted builds. Verify branch protection and workflow permissions. (PS.1)
- [ ] Release owners sign artifacts, independently verify signatures and archive checksums, provenance and a software bill of materials alongside the release. (PS.2, PS.3)

### Produce well-secured software (PW)

- [ ] Review dependencies and lockfiles for known vulnerabilities. Record findings and disposition. Review AI-generated changes under the same rules as human contributions. (PW.4, PW.7)
- [ ] Test malformed geometry, hostile model output and unauthorized tool calls. Review unsafe Rust and CUDA indexing. Run the GPU tests on an RTX A5000 with synthetic data and retain sanitized results. A successful kernel compilation alone does not verify execution. (PW.7, PW.8)

### Respond to vulnerabilities (RV)

- [ ] Before public release, publish and test a private reporting channel. Triage findings by impact and exposure, identify affected releases and track remediation. (RV.1, RV.2)
- [ ] Verify fixes, document root causes, add regression tests and check related components for the same defect. Record prevention changes in the release review. (RV.3)
