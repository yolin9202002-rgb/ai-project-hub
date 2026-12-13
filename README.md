# AI Project Hub (AIPH)

**Project Management · Knowledge Continuity · AI Coordination**

**Amplifying human capability without surrendering human agency.**

One Hub. Multiple Projects. Human Control.

**Human-led · Engineering-driven · Evidence-based**

An open-source, AI-native project management and knowledge continuity research framework for coordinating multiple AI-assisted projects, managing cross-project dependencies, sharing reusable agent skills and resuming work across AI chats and agents. It is document-based and does not require a hosted service.

[繁體中文](README.zh-TW.md) · [Quick start](#quick-start) · [Architecture](docs/architecture.md) · [Synthetic example](examples/README.md)

## Purpose

Managing several AI-assisted projects should not require people to reconstruct context, maintain duplicate reports or supervise every AI step. AIPH explores how a central management AI can derive useful portfolio insights from existing project evidence, coordinate dependencies and preserve continuity, while individual projects retain their own authority. Reducing management effort is a research goal, not a measured benefit of this candidate.

## Who is it for?

For AI-assisted developers, researchers and professionals managing multiple projects who need to recover project context, coordinate AI agents, prioritize blockers or preserve important decisions without another daily reporting system. Use AIPH alongside existing project tools, not as a replacement for them.

**Default: no new knowledge records.** Routine work stays in conversation; only explicit requests, completed major milestones with durable need, or actual continuity gaps warrant new records. Reuse existing evidence and consolidate only what is necessary.

## Core capabilities

| Need | Start with |
| --- | --- |
| Understand portfolio status, priorities and blockers | [Hub Management Skill](skills/aiph-hub-management/SKILL.md) |
| Integrate an existing project without replacing its rules | [Project Integration Skill](skills/aiph-project-integration/SKILL.md) |
| Preserve knowledge, decisions and evidence | [Management Protocol](system/MANAGEMENT_PROTOCOL.md) |
| Transfer context across sessions and agents | [Portable AIPH template](templates/AIPH.md) |
| Keep private data separate and preserve it during upgrades | [Workspace starter](templates/workspace/README.md), [Upgrade](docs/upgrade.md) |

## How it works

```mermaid
flowchart TD
    H[Human goals and authorization] --> B[Hub AI: portfolio analysis and coordination]
    B <--> A[Project AI A]
    B <--> C[Project AI B]
    A --> E[Execution AI: scoped work]
    C --> F[Execution AI: scoped work]
    A --> K[Private records and evidence]
    C --> K
    K --> B
    B --> H
```

Roles are not tied to a platform or a fixed number of agents. Portfolio views are derived from project records; they are not another source of truth. No automatic dispatch, monitoring or messaging is included. Read the [architecture](docs/architecture.md) for authority and data boundaries.

## Quick start

1. Extract and verify the candidate; read [Getting started](docs/getting-started.md). Create a separate private workspace from the [starter](templates/workspace/README.md), outside any public Git tree.
2. Configure your Hub AI with [startup instructions](system/HUB_INSTRUCTIONS.md), [framework profile](system/AIPH_PROJECT.md), [protocol](system/MANAGEMENT_PROTOCOL.md), [Hub skill](skills/aiph-hub-management/SKILL.md) and your actual private workspace profile. Supply referenced files explicitly if the AI cannot read them.
3. Give each existing project AI the [AIPH.md template](templates/AIPH.md) or authorized local framework access. Keep Part A unchanged; the project owns Part B. Submit the profile copy to the private inbox.
4. Ask Hub for a source-grounded overview, important blocker or next step. Share only necessary authorized sources; the framework grants no tool access or permission.

### Try a task with your AI

```text
Read the AIPH framework and the synthetic portfolio example. Identify the
most important cross-project blocker, cite the evidence, and propose the
next action and its owner. Do not invent access or create new records.
```

For AI assistants: use the [Hub Management Skill](skills/aiph-hub-management/SKILL.md) for portfolio coordination and the [Project Integration Skill](skills/aiph-project-integration/SKILL.md) for onboarding and continuity. Both provide descriptive SKILL.md metadata. Supply the referenced framework/profile files explicitly unless your environment has verified access; do not assume automatic discovery, installation or execution.

## Example: coordinating independent projects

The fictional ATLAS research project and LUMEN interface project illustrate a cross-project dependency, an evidence conflict and continuity from a recorded handoff. Start with the [synthetic portfolio input](examples/portfolio.md); see the [walkthrough](examples/README.md) for the expected analysis. These are fixtures, not actual project results or independent AI trials.

## Evidence and publication

**v0.1.0-rc.4 — public research preview.** RC4 tightens knowledge-record creation and improves task-oriented discovery; the original schema and T01–T10 criteria remain unchanged, with a supplementary no-routine-records regression check. Public preview status is distinct from formal release acceptance; independent AI/runtime validation remains pending. This is a file-based framework, not a standalone application, database, API or automated agent runtime. No independent runtime acceptance or causal improvement in quality, time, cost or human capability is established by static checks. See [acceptance plan](tests/ACCEPTANCE.md), [snapshot manifest](MANIFEST.md) and [changelog](CHANGELOG.md).

## Related Research

[Human-AI Engineering](https://github.com/yolin9202002-rgb/ai-management-engineering) explores reusable agent skills and engineering workflows. [AI-assisted Professional Development (APD)](https://github.com/yolin9202002-rgb/ai-assisted-professional-development) explores turning experience into structured professional knowledge. These independent research projects share a human-agency and capability-augmentation perspective; neither is required to use AIPH.

## License

[MIT License](LICENSE) — applies to the included public framework, documentation, blank templates and synthetic examples. It does not grant rights to users' private workspace records, private inputs, or separately sourced third-party materials. See the [acceptance plan](tests/ACCEPTANCE.md) for preview and formal-release conditions.
