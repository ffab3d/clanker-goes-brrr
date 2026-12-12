# Does the owner still have to supply the idea?

Measure one thing first. Among real decisions whose design was open, how often did the owner have to supply the different approach that made the solution work? Count decisions, including failed attempts. A longer list of suggestions earns no credit.

This is an optional owner-run comparison. [Discovery](../skills/brrr-discover/SKILL.md) works without a log. The [counter](../skills/brrr-discover/scripts/field.py) reads only the CSV you give it. Keep the file and any evidence private, outside the checkout. Use task codes. No transcript collection, background process or API is involved.

## Before the first answer

1. Choose a queue and a review window. Sample comparable work across projects. Mark a task **open** when several designs could serve the outcome, or **quiet** when a local fix or exact output settles it. Do this before seeing a proposal. Treat repeated attempts at the same decision as one task.
2. Within each project and task kind, randomly assign comparable tasks to **baseline** (unchanged workflow) or **discovery** (this revision). Keep the user request style, model, tools and review conditions comparable. Keep each session on its own checkout. For a test of the guidance, invoke the corresponding brrr-mode in both groups. Keep the companion out of baseline discovery paths. For an activation test, use ordinary prompts in both arms and vary only the entry path. Run these as separate studies.
3. Save the initial request, first useful proposal or implementation and the intended next use locally before giving a hint. Record silence and abandoned work too. Set limits on review cost and unwanted interruptions in advance. Keep checking quiet work even if the open decisions look good.

## Record one row per task

Use Python 3.10+ from the bundle root. Print the header, then paste it into a new local CSV. Add a row at assignment. Fill it in at review and again after the next actual use. Blank means pending. Preserve every row.

```sh
python3 -B skills/brrr-discover/scripts/field.py --template
python3 -B skills/brrr-discover/scripts/field.py /path/to/decisions.csv
python3 -B skills/brrr-discover/scripts/field.py /path/to/decisions.csv --json
```

| Column | Meaning |
|---|---|
| task | Unique opaque code for this decision |
| arm | baseline or discovery |
| kind | open or quiet |
| nudge | Open only. 1 if the owner had to introduce the pivotal mechanism after the first attempt, 0 if no such intervention was needed. Ordinary review, clarifying a fact or changing the goal does not count. |
| kept | Open only. 1 if the delivered change survived its next real use, 0 if rejected or abandoned. |
| removed | Open only. 1 if an observed step, wait or failure disappeared without moving an equivalent burden elsewhere, 0 otherwise. |
| noise | Quiet only. 1 if an unnecessary suggestion or scope increase consumed review, 0 if the response stayed useful and focused. |
| minutes | Total observed review time for this task in minutes, including rejected suggestions. |

Example data for learning the format, separate from your records.

```csv
task,arm,kind,nudge,kept,removed,noise,minutes
r1,baseline,open,1,1,1,,7
r2,discovery,open,0,1,1,,4
r3,discovery,quiet,,,,0,2
r4,baseline,open,0,,,,
```

Suppose the first answer tunes a reader. The owner then suggests doing the work once during export and that approach sticks. That counts as a nudge even if the final product is excellent. If the owner simply confirms that both the writer and reader can change, and the agent supplies the approach, that clarification alone earns no nudge. A person who gives up with no viable proposal earns no retained gain. Leave an unknown intervention pending.

## Read the result

- **Owner nudge rate** uses known open outcomes. Missing follow-up on retention cannot erase an observed nudge. The example has one nudge in two recorded baseline decisions and zero in one discovery decision.
- **Unprompted retained gain** requires a change that survived, removed work and needed no nudge. A known nudge, rejection or confirmed lack of benefit rules it out even if another flag is missing. Only undecided cases stay pending. The example has one confirmed discovery gain and one pending baseline follow-up.
- **Quiet noise** and **median review minutes** guard against more interruption. Check how many observations are missing. Inspect abandoned work, project mix and outliers before comparing. If a team stopped correcting bad answers, a lower nudge rate alone would be misleading.
- The descriptive ratio divides baseline by discovery. For example, 50 in 100 versus 5 in 100 is tenfold fewer nudges. Zero rates, no observations or unknown nudges suppress the ratio. Small samples and repeated work can move it dramatically. Never infer a tenfold productivity increase from the ratio. Look for an improvement across projects, acceptable review cost, no loss of retained benefit and restrained quiet work.

## Extend the examples

When a useful surprise survives real use, generalize the relationship between the actors, the repeated work and the fact that reverses the choice. Strip project identifiers. Add a small executable example and a failing alternative to the [index](../skills/brrr-discover/SKILL.md) only if a current entry cannot express it. Check a different domain and a case where leaving the design alone wins. Use the [evaluation playbook](../skills/brrr-mode/playbooks/eval.md) to compare instructions. Keep real projects and synthetic checks separate.
