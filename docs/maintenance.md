# Repository maintenance

Read and edit this repository in a complete clone. Keep `skills/*/SKILL.md` in place. Cursor and other agents do not install these files automatically. [llms.txt](../llms.txt) provides navigation only. Do not copy `skills/` into a private skills folder as an installation method. See the [changelog](../CHANGELOG.md) for documentation changes. Run `python3 scripts/check_docs.py` after editing. Passing this check does not validate trading performance.

Keep analysis skills separate from data adapters. No adapters are included. Do not add one during maintenance.

## Private copies on the original host

The following applies only to the original host. A clone includes none of its private files or routines.

| Repository | Private copy on original host | Maintenance notes |
| --- | --- | --- |
| `skills/liquidity-repair` | `liquidity-repair-trade-review` | Names and paths differ. The private copy is outside this repository. Other users should follow the repository version. Leave the original host unchanged. |
| `skills/pre-open-overnight-risk-check` | Private copy with the same name | The private file is separate. Do not claim the original host has loaded the repository version. |

The original environment also has three private routines. Their definitions are absent from the repository and any clone. Never describe them as repository tasks. Do not export, disable, add or modify routines on that host for consistency.

## Extending the repository

Prefer editing an existing skill or a guide under `docs/`.

[Short-Term Dialogue Principles](../skills/short-term-dialogue-principles/SKILL.md) is a separate protocol for conversations. It excludes fields, data retrieval and judgments. Its own file keeps the protocol intact across both observation skills. Do not create another skill for each new check.

- Add observation fields to `skills/liquidity-repair`. In [coverage](../skills/liquidity-repair/coverage.md), mark each as a confirmed interpretation, original procedure, later extension or unresolved choice.
- For new evidence or execution grades, update the [evidence contract](evidence-contract.md), [trade record](trade-record.md) and [review card](templates/review.md). Keep only links in the observation skills. Preserve existing plan snapshots and version rule changes separately.
- Place synthetic walkthroughs in `docs/examples/synthetic/` with `synthetic: true`, a frozen as-of time and expected answers to the three questions. Never approve an incomplete or unexecutable case.
- Place individual trade histories in `docs/cases/`. Identify self-reports and broker verification, and explain that case prices do not set general thresholds.
- There is no stable data retrieval script. If a read-only adapter becomes available later, share one across the observation skills. Avoid separate skills or interfaces for closing checks, margin data and average trade prices.

Leave the 20-day window, suspensions, price adjustments and doji ratios unresolved until specified in the current configuration. Never invent a precise default multiple during maintenance. Only the caller sets maximum data age.

## Publication boundaries

Eligible material includes the discipline, blank templates, four skills, synthetic examples, trade reports aggregated from the local ledger using only public fields, and individually authorized trade histories.

Exclude account and broker identifiers, other holdings, total capital or total market value, percentages revealing total capital, keys, private recipients, routine IDs, local paths and uncompressed raw retrieval logs. Keep completed plan and review cards private by default. The published individual case is an exception to that default and still respects these exclusions. The local ledger contains share counts, fees and amounts. Keep it in the ignored `private/` directory. Never commit it or link to it in Markdown.

Keep material from other research repositories out of this repository.

## Example times

The sample configuration times 08:30, 09:00 and 15:15 illustrate historical plans only. They reveal no definitions of the three private routines and guarantee no delivery time. Cloning creates no scheduled tasks. If a task configuration expands closing checks from pattern-only alerts to daily volume comparisons across three stocks, identify this as a later extension dating from 2026-11-13. The repository does not run that configuration.
