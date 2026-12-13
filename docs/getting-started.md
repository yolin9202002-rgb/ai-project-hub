# Getting started

## Hub setup
Extract the candidate into a framework directory. Verify MANIFEST.md against actual files before using it. Do not store real user data here. Copy templates/workspace to a sibling private root (not inside any public Git tree), fill WORKSPACE.md, and keep its knowledge index. Create inbox/raw/reports/project directories only when needed. If using an AI without file access, maintain the private files yourself and provide selected attachments. Do not require any particular platform or paid API.

For a file-capable AI: explicitly designate authorized framework and workspace paths; read system/HUB_INSTRUCTIONS.md, system/AIPH_PROJECT.md, system/MANAGEMENT_PROTOCOL.md, skills/aiph-hub-management/SKILL.md and private WORKSPACE.md. Read the integration skill when onboarding. For chat: attach those four framework files and private WORKSPACE.md, paste the startup instruction into the existing persistent instruction if supported and authorized. When needed attach templates/AIPH.md (includes integration skill), or attach the integration skill under distinct transport filename `PROJECT_INTEGRATION_SKILL.md`; keep the Hub skill as `HUB_MANAGEMENT_SKILL.md` if uploading both. Only attachment names change; content/version do not. Confirm actual reading; neither persistent instructions nor attachment loading is guaranteed. Provide necessary current index/records on demand.

Example first request: “Read the attached framework and my workspace profile. Identify actual access, scope and version. Help me register my existing projects and propose a source-grounded portfolio view. Do not write, publish or invent current state.”

## Project setup
For chat, attach templates/AIPH.md, ask the project AI to read existing specs and complete Part B only, and paste its minimal AIPH trigger into its existing project instructions. Save the filled file in the project and submit a copy to the private inbox. For a file-capable AI use actual authorized paths to skill, protocol and existing profile; send a portable profile copy. Hub confirms identity with user, preserves source and adds navigation only with authorization. Do not re-register existing IDs or overwrite old profiles. A project may proceed with its own normal work while registration is pending.

## Day-to-day
Use natural requests: “What is the most important cross-project blocker?”; “Find prior research on this problem”; “Prepare a handoff for a fresh AI”; “Review the actual test evidence.” Provide only material changes. Hub may draft decisions and coordination requests; user transports them if no authorized channel exists. For filing, review the proposed scope, IDs, target, evidence and authorization once per useful batch. No mandatory daily report. Default to no new knowledge records. Follow protocol section 1; routine work stays in conversation. Use one necessary record at a completed major milestone or actual continuity gap, or on explicit request; reuse sufficient existing material.

## Try without private data
Use the [synthetic case](../examples/README.md) and [acceptance plan](../tests/ACCEPTANCE.md) in an isolated temporary private workspace. Example files are not registered or approved user records. Do not confuse example outcomes with real runtime verification.
