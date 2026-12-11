### Authoring or modifying a skill

Build concise instructions for the next Codex session.

1. Read the existing skill and relevant resources. Use the available **skill-creator** guidance for authoring and the user's actual destination. Editing repository source is distinct from installing or modifying a personal skill.
2. Keep the name and description focused on the task trigger. Make the body a short workflow or router, with details loaded only when needed. Use the current Codex metadata convention; do not invent tool arguments or model names.
3. Validate frontmatter, relative links, scripts, and referenced capabilities. Run changed scripts on representative safe inputs. Use an independent realistic task when a substantial workflow change needs a behavioral check; give the worker raw artifacts and the user's task without leaking an expected answer.
4. Inspect the resulting diff and update its destination through the authorized workflow. Use **Opening a PR** for repository work when requested. Do not silently install the skill into a user's configuration.

Keep instructions that change a decision. Prefer an executable invariant or a reference to the real source over repeated policy prose.

**Reply:** what changed, how Codex will use it, validation evidence, and any unverified capability.
