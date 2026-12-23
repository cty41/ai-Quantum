# Review card

Complete this blank template after the trade or observation ends. Link it to the original [trade plan](trade-plan.md). Preserve the plan snapshot. Put rule changes in a new version and log them below. Follow the [evidence contract](../evidence-contract.md) for grading and the [trade record](../trade-record.md) for the three questions.

Review three matters separately. Compare the price difference against the costs and fills recorded at the time, check compliance with the rules then in force and consider whether the rules need revision. Preserve the original conclusions and agreed exit regardless of subsequent prices or news. Record process failures such as missing information published over lunch or prematurely dropping pending measures from the calendar.

This repository is public. Do not commit completed cards without separate authorization. Exclude accounts, broker identities, other holdings, total capital, ratios to total capital, keys and local paths. One result cannot establish a statistical edge.

- Cutoff (original time zone / Asia/Shanghai):
- Caller-specified maximum data age — unspecified / specify. The repository has no validated default. If data exceeds this limit, age cannot be determined, core data is missing or conflicting, or a required calculation basis remains unresolved, include “check incomplete” (检查不完整) in the overall conclusion and list the affected judgments. Never rule out risk or infer a statistical edge from such data.
- Corresponding plan version:
- Review date:
- Security and market:
- Planned holding window (separate from actual start and end):
- Planned start:
- Actual end:

## Execution evidence

Keep these three categories separate. Never invent fills for dates without user reports.

- Advice — time and content. Advice establishes no fill. Did anyone place orders on the investor's behalf?
- Investor report — price, quantity and time range. Exact exchange timestamp available? Yes / no
- Broker verification — yes / no. Without it, never describe net returns as audited. If available, record only the execution ID and time for this trade. Omit account identifiers.

## Actual fills and costs

Fill in quantities, prices and amounts from this record only. If there was no fill, write “no fill”.

- Reported or verified quantity:
- First reported price:
- Cost basis (if different from the first reported price) — this does not establish the original fill price.
- Amount at cost (quantity × cost basis) — qualify any reference to original principal.
- Reported or verified sale price and amount:
- Price difference — if sale fees or interest remain unsettled, use only “Price difference on the reported cost basis before outstanding sale fees or financing interest.”
- Purchase fees included in cost basis — yes / no / unknown
- Commission, taxes and fees:
- Slippage:
- Financing interest (write “none” if unfinanced or “unconfirmed” if uncertain):
- Other costs:
- Total costs — leave net profit or loss blank if total costs are unknown.

## Failed execution and rule constraints

- T+1 restrictions:
- Price limits, suspensions, gaps or lack of counterparties:
- Cases where the trigger price or planned quantity could not be executed:
- Did minimum trading units prevent the planned split?

## Excursions, exit and deviations

Calculate maximum favorable and adverse excursions only with the precise purchase timestamp and full subsequent price path. Otherwise write “cannot formally calculate”. A quoted high does not establish the best executable sale price or a definite missed gain.

- Maximum favorable excursion:
- Maximum adverse excursion:
- Exit reason:
- Were entry, continued holding and exit handled separately?
- Deviations from plan:
- Was the protective reference raised only after confirmation of a higher valid pullback low?
- Was the protective reference lowered? If so, why at the time?
- Were sessions and completed bars verified at the time? What was missing?
- Were long-term fundamentals used only to check for sudden material adverse events within the window?

## Facts, interpretations and unvalidated parameters

- Facts verifiable as of the market timestamp:
- Interpretation:
- Unvalidated parameters used (write “none” if absent):

## Three separate review judgments

- Price difference relative to recorded costs and fills — no audited net profit or loss claim if fees or interest are unknown.
- Compliance with rules then in force — compare T+1, sellable quantity, board price limits and minimum order unit against the snapshot. Missing snapshot inputs make execution a “check incomplete” (检查不完整) finding.
- Should the rules change? No / propose a new version. Preserve the old snapshot.

## Three questions for this check

- Data:
- Structure:
- Execution:
- Overall conclusion — include “check incomplete” (检查不完整) for insufficient, stale or conflicting data or an unresolved basis.

## Validation status

- Were rules frozen before seeing this outcome?
- Is this only a single event?
- Has out-of-sample testing covered multiple events and securities?
- Did testing include slippage, taxes, fees, financing interest and failed execution?

Do not discuss a statistical edge from this card until all four checks support it.

## Rule change history

Write “none” if unchanged.

- Change date:
- Before:
- After:
- Reason (never to fit this outcome):
