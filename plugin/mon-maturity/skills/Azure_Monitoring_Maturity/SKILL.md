---
name: mon-maturity
description: use when a user asks to assess, review, or score monitoring or observability maturity of an azure estate, or requests a monitoring gap analysis and remediation plan. orchestrate resource_discovery then mon_maturity then mon_remediation to inventory monitoring signals, score observability, alerting, slos, automation, and coverage, and produce prioritized remediation. generate svg architecture and flow diagrams and pdf assessment and remediation reports. not for live incident triage or generic azure monitor how-to.
---
# Monitoring Maturity for Azure SRE Agent

## Trigger and boundaries
- Use for Azure estate monitoring maturity assessment, gap analysis, or improvement roadmap.
- Route live incident triage to the default incident workflow. Route generic Azure Monitor how-to to azure-monitor.
- Run **resource_discovery → mon_maturity → mon_remediation** in order. These are workflow stage names; do not assume separate custom agents exist or that text alone creates handoffs.
- Scope only authorized subscriptions/resource groups/tags supplied by the user or agent resource access. If several subscriptions are available and no scope is supplied, request selection. Never embed a subscription, tenant, storage account, resource group, region, or company name.
- Prefer the Azure SRE Agent's read-only Azure tools with user-assigned managed identity. Discover tool availability before running. Never request keys or embed credentials. Do not execute Azure configuration changes, including remediation.
- Use a single UTC run ID and a filesystem-safe timestamp; default to UTC, with local time only when explicitly configured. Scheduling is external and opt-in.

## Stage 1: resource_discovery
Read `references/resource_discovery.md`. Enumerate resources and verified dependencies; include resource IDs, type, region, resource group, discovery status, evidence, and confidence. Use Azure Resource Graph and relevant resource-specific read APIs where available. Include partial failures, and do not invent dependencies. Hand off `discovery.json` with all active resources. Stop with a scope/no-resources explanation if nothing was found.

## Stage 2: mon_maturity
Read `references/mon_maturity.md`. Verify platform metrics, diagnostic settings, logs, traces, alerts/action groups, SLOs, dashboards, coverage and automation against observed evidence. Score five pillars using the configured default weights: Availability 25%, Performance 25%, Scalability 15%, Security & Compliance 25%, Operational Excellence 10%. Assess controls as None=0, Basic=25, Standard=50, Advanced=100; use Not Applicable and Insufficient Data separately. Do not infer absence from inaccessible APIs. Report score coverage and unknown controls; no overall numeric score when evidence is insufficient to make a meaningful assessment. Emit `assessment.json` and a contract-valid `remediation_handoff.json` containing only confirmed gaps. If no confirmed gaps, skip remediation planning.

## Stage 3: mon_remediation
Read `references/mon_remediation.md`. Validate the handoff with `scripts/validate_handoff.py` when execution is available. Produce prioritized, **review-only** remediation with implementation, pre-check, verification, rollback, risk and owner. Never run state-changing commands or scheduling tools, even with an approval flag. Approval and execution belong to a separate authorized operator or pipeline.

## Deliverables
- Executive assessment PDF, technical assessment PDF, remediation plan PDF (when confirmed gaps exist).
- Dependency architecture SVG, monitoring architecture/flow SVG, remediation roadmap SVG.
- JSON stage outputs, evidence references, and manifest of actual generated files.
- Use available document/diagram generation tools to create actual artifacts. Do not claim a file was created if it was not. Do not invent Azure results or produce a synthetic score without labeling it as a demonstration.
- Optional Blob upload only when explicitly requested and configured via runtime environment/agent settings; use managed identity, verify upload, and report failure. Default to local artifacts. Never assume a company-specific storage account or knowledge database.

## Validation and confidentiality
- Ensure scope consistency, unique gap IDs, supported handoff version, evidence for every finding, and no inferred missing configuration.
- Scrub secrets, tenant IDs, subscription IDs, internal endpoints, names and resource identifiers from reusable plugin files. Runtime reports may contain authorized resource identifiers but must not include secrets.
- Do not package user-specific run outputs with the reusable plugin.
