---
name: setup-pstack
description: "Check that the Codex brrr workflow can find its skills, repository instructions, tools, and verification commands. Use for $setup-pstack, setting up this backport, or diagnosing missing workflow capabilities."
---

# Set up pstack for Codex

Inspect the current environment and make the requested setup usable. Keep the user's existing Codex model, reasoning level, and permission settings. The [runtime contract](../../docs/codex-runtime.md) describes the execution rules.

## 1. Find the instructions and skills

Follow Codex's instruction hierarchy from the repository root through the working directory, preferring `AGENTS.override.md` over `AGENTS.md` in the same directory, plus any instructions scoped to files you will touch. Honor the global instructions already loaded. Do not overwrite them with a second policy file.

For ordinary engineering requests, check whether the [discovery companion](../brrr-discover/SKILL.md) is available independently or named in the project's instructions. A link to the full workflow alone supports explicit runs. See [project setup](../../docs/guide/01-setup.md#use-discovery-on-ordinary-requests) if the user wants proactive help. Preserve a choice to keep it explicit.

Locate `brrr-mode` in the session's skill catalog or from a supplied path. Read its `SKILL.md`, and confirm that the sibling skills and referenced resources exist. A repository's top-level `skills/` folder is source; do not report it as installed merely because it exists.

For a standard local Codex installation, repository skills are discovered under `.agents/skills/` and user skills under `~/.agents/skills/`. Follow the current environment's skill installation mechanism when it provides one. Preserve the complete bundle's relative structure, because skills reference siblings and shared docs. Use the repository README's installation instructions. Change installation or configuration only as needed for the user's setup request.

## 2. Check capabilities

Inspect the tools actually offered in this session. Record whether you have repository read/write access, a shell, native delegation, GitHub access, and any UI/browser tools the project needs. Do not assume a tool name, parameter, separate machine, network permission, or background scheduler exists.

Use the current model and effort for all roles by default. A request to change models or effort is handled through the supported Codex configuration or tool options after checking availability. Do not create a separate pstack model registry, probe guessed model slugs, or silently change global settings.

## 3. Ground verification in the project

Read the repo's run/build/test scripts and existing verification skills. Identify the smallest commands that verify the expected work and any required repository gates. Run cheap read-only readiness checks when they resolve a real uncertainty. Do not install a new harness, launch costly suites, or author formal models merely to finish setup.

Check whether the project can drive the real app and capture evidence, not just compile it. If the setup request includes filling that gap, use **create-verification-skill** to discover launch, doctor, drive, observe, and cleanup paths. For a requested formal check, **create-formal-verification-skill** can identify a costly invariant, choose a suitable verifier, and record its bounds. Point to existing verification/maintenance skills when they already cover the need; do not create duplicate harnesses or impose formal modeling on an ordinary setup.

If a needed capability is missing, choose an available path: sequential work without delegation, repository tests without a live browser, or source review when execution is unavailable. State what that path cannot verify. Respect actual approval and sandbox boundaries; these instructions do not grant access.

## 4. Finish

Report how to invoke `$brrr-mode`, the source or installation path you verified, working verification commands, and concrete missing capabilities. Distinguish readiness from checks actually run. Continue any authorized setup fixes. Only ask for a decision when the remaining step requires information, access, or a consequential choice the user has not already supplied.
