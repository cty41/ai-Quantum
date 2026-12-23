# Hold versus sell now

The [discipline](strategy.md) compares future upside and downside from here with selling now. Original cost does not enter that baseline. This calculation adds no entry, profit-taking or protection rules.

```
python3 scripts/hold_sell.py docs/examples/hold-sell/synthetic-unknown.json
```

The offline program checks decimal arithmetic and inputs. It cannot establish whether holding is preferable or validate a strategy. It fetches no quotes, connects to no broker and places no orders.

## Incremental net cash

Subtract net cash from selling now at the specified price from net cash after holding to each scenario and selling then.

For each sale apply slippage to the fill price once, then compute proceeds using that price. Deduct the higher of minimum and rate-based commission plus applicable selling tax once. Deduct only future financing interest avoided by selling now from the holding path. Exclude sunk purchase costs and accrued interest.

Use CNY per share, shares rather than lots, and CNY cash. Gross price spread can differ from the after-cost cash difference.

## Inputs

Classify each price and probability.

| Value | Meaning |
|---|---|
| `sourced_observation` | Opened source with retrieval time, as-of, session, units and adjustment basis |
| `user_assumption` | Caller assumption |
| `hypothetical_stress` | Hypothetical stress scenario |
| `empirically_estimated` | Probabilities only. No validation of win rates here. |

Stop on missing costs. In `zero_cost_teaching` set every cost explicitly to zero. Output identifies the teaching assumption. Zero costs outside teaching mode are also flagged.

Probability is optional. Without it the break-even threshold remains available but actual expectation is “cannot estimate” (无法估计). Never invent a probability or present an input as a measured win rate. Reference the frozen plan ID and append timestamped scenarios without editing it.

## Limits

Only `two_outcome_first_hit` is implemented. Assign p to the upper outcome and 1−p to the lower. Neither expiry without a hit nor the ordering of two possible hits is modeled, so real analysis remains **check incomplete**.

The break-even p* makes the conditional increment zero. Report it unclipped even outside [0,1]. Equal increments leave it undefined. A higher upper outcome or lower fees change assumptions without establishing that holding is better.

| Question | Report separately |
|---|---|
| Arithmetic | Incremental net cash, threshold and optional conditional increment. Label conditional even with incomplete evidence. |
| Evidence | Missing price, cost, window, cutoff or source means check incomplete. |
| Structure | Structure not assessed this check (本次未评估结构). Assess in liquidity repair. |
| Execution | Unspecified board limits or unverified current price mean check incomplete. T+1 restrictions, blocking gaps or daily limits, insufficient sellable shares or invalid lot size mean plan not executable under current rules. |

Include **check incomplete** (检查不完整) and **cannot estimate** (无法估计) overall. Keep any separate feasible-sale verdict out of the overall result. Neither that verdict nor a positive conditional expectation instructs holding.

See [examples](examples/hold-sell/README.md) for synthetic inputs and one case-specific retrospective. For an initial entry from flat, `python3 scripts/entry_scenarios.py 100 110 90 80` illustrates argument order using invented numbers. `--win-cost` and `--loss-cost` specify scenario-specific total round-trip costs in CNY per share, default zero.
