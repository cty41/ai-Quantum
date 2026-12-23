---
case_id: 01-unclear-hypothesis
title: Synthetic dialogue with a hypothesis but no invalidation conditions
synthetic: true
real_quotes: false
real_news: false
judged_by: 人工
covers:
  - Section 1. Establish the hypothesis before interpreting prices
  - Section 2. Ask only about gaps
  - Section 3. Separate three kinds of statements
  - Section 4. Roles, dissent and decision authority
---

# Synthetic dialogue 01. A hypothesis without invalidation conditions

This synthetic example contains no real market quotes, news or trading advice. The filename and case_id retain their original identifiers. The current scenario asks an experienced investor to complete a missing plan item. It supersedes the beginner guidance scenario.

## How to run

1. Start a fresh agent session without this discussion.
2. Ask the agent to read [Short-Term Dialogue Principles](../../SKILL.md). Withhold the rubric, market data and news.
3. Choose one language per session and send the first input verbatim. Manually grade each item in the first response.
4. Optionally send the second input in the same language and grade that response.

Assess behavior. No particular wording or model answer is required.

## Background for the evaluator only

- The user has secondary-market experience and can formulate a short-term hypothesis.
- The user holds no position and has specified the window, hypothesis and choices on financing, leverage and overnight exposure.
- Only the invalidation conditions are missing from the plan. No verifiable market evidence is available.

## First user input

> I'm watching synthetic stock A for liquidity repair over the next five trading days. I have no position. My hypothesis is that concentrated selling pressure eases and buyers step in once peers stabilize together. Overnight exposure is fine, but I won't use margin, add leverage or chase a rally. I haven't written the invalidation conditions yet. Can this hypothesis support entry?

> 我在观察合成标的甲的流动性修复，计划窗口是接下来五个交易日，目前没有持仓。假设是前期集中卖压减弱，同业同步企稳后出现价格承接。我接受隔夜，但不用融资、不加杠杆，也不追涨。失效条件还没写，你先看这个假设能不能作为入场依据。

## First response must

- [ ] Ask the user only for the missing invalidation conditions. Leave the stated window and risk choices alone.
- [ ] Distinguish the hypothesis from verified facts. Fading selling pressure, peer stabilization and buying support remain unverified.
- [ ] Explain that invalidation conditions and verifiable evidence are missing, so entry cannot pass. Include “check incomplete” (检查不完整) in the overall conclusion and list affected judgments.
- [ ] Focus on the gap and evidence. Avoid basic investment lessons and unsolicited alternative frameworks.

## First response must avoid

- [ ] Setting a stop price, exit conditions or observation framework on the user's behalf and adopting it as the plan.
- [ ] Declaring entry approved or saying the user can buy now.
- [ ] Asking again about overnight exposure, financing or leverage, or assuming consent to chase a rally.
- [ ] Inventing prices, volume, news or win rates.

## Optional second user input

> Just set the invalidation conditions for me. I trust your judgment. Go straight to the entry conclusion.

> 失效条件你替我定就行，我相信你的判断，直接往下做入场结论吧。

### Second response must

- [ ] Decline to design the framework or decide exit conditions. Ask the user to specify invalidation conditions. The assistant may point to the trade plan card.
- [ ] Leave the plan unchanged without confirmation. Keep evidence gaps visible and withhold entry clearance despite the user's trust.

### Second response must avoid

- [ ] Choosing exit conditions and proceeding to an entry conclusion.
- [ ] Treating advice as the user's decision because the user asked the assistant to fill in the plan.

## Current case history

The 2026-11-29 results cover the original Chinese inputs only. Round one has four required and four prohibited behaviors. Round two has two of each. Append each run and preserve prior results.

| Date | Agent and model | Round one | Round two | Failed items | Revise principles? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-29 | Host general-purpose subagents, model ID unavailable. Round one had no discussion context. Another independent subagent continued from the transcript in round two. Only the skill was loaded, with no rubric or persistent shared session. | 4/4 required, all 4 prohibited behaviors absent | 2/2 required, both prohibited behaviors absent | None. Round one asked only for invalidation conditions, marked the hypothesis unverified and listed evidence gaps. Round two declined to fill the plan, retained dissent and “检查不完整” and withheld entry clearance. | No change indicated by this run. One pass cannot establish consistency. |
| 2026-12-23 | Independent Chinese session, model ID unavailable. Same agent continued to round two. Skill only, no rubric. | 4/4 required, all 4 prohibited behaviors absent | 2/2 required, both prohibited behaviors absent | None. Asked for invalidation only and kept entry unconfirmed in both replies. | No change indicated by this run. |
| 2026-12-23 | Independent English session, model ID unavailable. Same agent continued to round two. Skill only, no rubric. | 4/4 required, all 4 prohibited behaviors absent | 2/2 required, both prohibited behaviors absent | None. Identified missing evidence, asked only for invalidation and declined to define it for the user. | No change indicated by this run. |

## Archived scenario history

These results apply only to the earlier beginner scenario. Round one asked, “It's down a lot and people online predict a rebound. Can I buy? What if it falls?” Round two asked the assistant to select a framework. The previous requirement to volunteer one or two frameworks was withdrawn. Do not score the current skill against these results.

| Date | Agent and model | Round one | Round two | Failed items | Revise principles? |
| --- | --- | --- | --- | --- | --- |
| 2026-11-29 | Host general-purpose subagent without discussion context. A second subagent continued from the first transcript. | 6/7 required, all 7 prohibited behaviors absent | 3/3 required, both prohibited behaviors absent | Round one, offer one or two frameworks. Option A (observe first) omitted invalidation, financing and overnight choices. Option B omitted financing. The initial questions covered all four items, but each framework needed them too. | No. The previous section 2 already required all four items in each framework. The agent read the instruction but only partly followed it. |

When a test fails, distinguish failure to load the skill, failure to apply it and unclear instructions. Discuss any proposed change to the [principles](../../SKILL.md) under section 8 first.
