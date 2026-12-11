### Authoring or modifying a skill

Preserve the specialist workflow and write it so the next Codex session can carry it out.

1. Read the existing skill and relevant resources. Use the available **skill-creator** guidance for authoring and the user's actual destination. Editing repository source is distinct from installing or modifying a personal skill.
2. Keep the name and description focused on the task trigger. Separate harness assumptions from specialist knowledge before editing: a foreign tool call may need a Codex mechanism, while its diagnostic method, examples, decision criteria, and output contract still belong in the skill. Preserve those details on demand rather than replacing them with generic advice. Remove a redundant or obsolete instruction only with a specific reason. Keep the top-level router short and retain depth in the relevant leaf or resource. Use current Codex metadata and actual tool capabilities. For this bundle, consult [model tuning](../references/model-tuning.md) before introducing model-specific advice.
3. Validate frontmatter, relative links, scripts, and referenced capabilities. Run changed scripts on representative safe inputs. Use an independent realistic task when a substantial workflow change needs a behavioral check; give the worker raw artifacts and the user's task without leaking an expected answer.
4. Inspect the resulting diff and update its destination through the authorized workflow. Use **Opening a PR** for repository work when requested. Do not silently install the skill into a user's configuration.

Keep instructions that change a decision, including examples and rationale needed to apply them correctly. Reference shared workflows and authoritative sources rather than duplicating them, while keeping the leaf usable for its specialist task. Check the diff for accidental loss of expertise as well as obsolete harness syntax.

**Reply:** what changed, how Codex will use it, validation evidence, and any unverified capability.
