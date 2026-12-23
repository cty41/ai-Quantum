# Source guide

These are candidate entry points for the [pre-open check](SKILL.md). They provide neither live connections nor trading rules. No live access test was performed when compiling this guide. Record actual access in each run without implying continuing availability.

## How to use the list

1. Prefer a licensed quote source that the caller can lawfully access and actually open. Record name and retrieval time.
2. Otherwise search for a public page and open the direct quote or article URL.
3. Search snippets, titles and caches help locate pages but cannot establish a current price.
4. If access fails, you may try another candidate within the delivery window. At cutoff stop retries and report gaps. Missing, stale or conflicting core data require **check incomplete** (检查不完整) overall. Identify affected judgments and never infer safety.
5. Never claim success for failed or unattempted access.

Only include paid terminals such as Bloomberg if the caller already has lawful access. Do not bypass paywalls or use or distribute shared credentials.

## Candidate entry points

| Candidate | Role | Address | Limits |
| --- | --- | --- | --- |
| Caller-authorized licensed provider | First choice when accessible | Supplied by caller | Never assume authorization |
| Nasdaq | Exchange page for Nasdaq-listed securities | https://www.nasdaq.com/ | Open the security page and distinguish regular close, after hours and page update time |
| Yahoo Finance | Third-party quotes | https://finance.yahoo.com/ | Never label as official exchange data. Reject snippets and caches |
| Other public quote vendors | Traceable, accessible third parties | No fixed list | Caller identifies name and direct URL |
| Issuer investor relations or newsroom | Company releases | Company website | Use first publication and the original release |
| Shenzhen Stock Exchange (深交所) | Schedules and notices | https://www.szse.cn/ | Required. Verify actual trading days and closures, including weekday holidays |
| Shanghai Stock Exchange (上交所) | Schedules and notices | https://www.sse.com.cn/ | Same requirement |
| Beijing Stock Exchange (北交所) | Notice board | https://www.bse.cn/ | Attempt every time. If inaccessible, record unavailable without implying safety |
| China Securities Regulatory Commission (证监会) | Notice board | https://www.csrc.gov.cn/ | Required. Verify originals even for favorable rules |
| CNINFO (巨潮资讯) | Listed company statutory disclosures | http://www.cninfo.com.cn/ | Use original notice text |
| Cailian Press (财联社) | Independent Chinese news discovery | https://www.cls.cn/ | Try at least one of 财联社, 上证报 or 新华财经. Reprints cannot corroborate. Verify important conclusions against official originals |
| Shanghai Securities News (上海证券报 / 上证报) | Independent Chinese news discovery | https://www.cnstock.com/ | Same requirement |
| Xinhua Finance (新华财经) | Independent Chinese news discovery | https://www.cnfin.com/ | Same requirement |
| US SEC EDGAR | Original filings | https://www.sec.gov/edgar | For US reporting obligations. Use the filing's timestamp |
| Reuters | Traceable wire reporting | https://www.reuters.com/ | Open the direct story. Syndication adds no independent source |
| CNBC | Traceable financial reporting | https://www.cnbc.com/ | Same requirement. Open the article itself, beyond social reposts |

Other mainstream reports with author, timestamp and original link may be added to this run's record using the actual URL opened. Leave the default list unchanged. Social posts belong only in **Unverified leads** (未核实线索).

## Independence

Two sites carrying one wire, notice or press release count once. Independent corroboration requires a separate original document or original reporting with its own sourcing.

## Per-run access log

For each page or attempt, enter the following in the evidence index. This guide cannot prefill them.

- Candidate name and direct URL actually accessed.
- Retrieval time in the original zone and Asia/Shanghai.
- Outcome — opened, failed, snippet or cache only, or not attempted in the window.
- On failure, which alternative was tried before cutoff or whether the gap was delivered.

## Relationship to the discipline

The [discipline](../../docs/strategy.md) does not adopt external trading rules. Use these pages only for calendars, quotes and original news. A media section cannot become an entry criterion.
