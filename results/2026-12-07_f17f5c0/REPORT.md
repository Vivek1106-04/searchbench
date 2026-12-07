# searchbench report: 2026-12-07_f17f5c0

> **Warning: judge agreement with human labels is below 0.6 (no human labels).** Treat support@5 differences as provisional. See Judge validation.

60 tasks, 3 vendors, k = 5, content cut to 2000 characters. Primary judge `gemini-3.1-pro-preview`, second judge `gemini-3.5-flash-lite`. 95% CIs by bootstrap over tasks.

## Headline

| vendor | support@5 | domain_hit@5 | cited rank (n) | p50 ms | p95 ms | USD / query | error rate | median chars |
|---|---|---|---|---|---|---|---|---|
| exa | 0.98 [0.96, 1.00] | 0.93 [0.87, 0.98] | 2.02 (60) | 1421 | 2950 | 0.0070 | 0.0% | 546 |
| firecrawl | 0.83 [0.74, 0.92] | 0.65 [0.53, 0.77] | 2.51 (53) | 1368 | 3417 | 0.0076 | 0.0% | 148 |
| tavily | 0.92 [0.85, 0.97] | 0.38 [0.27, 0.50] | 2.23 (57) | 1403 | 3375 | 0.0080 | 0.0% | 938 |

![cost vs support](cost_vs_support.png)

## Pairwise support@5 (paired bootstrap)

| comparison | difference | verdict |
|---|---|---|
| exa - firecrawl | 0.15 [0.07, 0.23] | significant |
| exa - tavily | 0.07 [0.02, 0.13] | significant |
| firecrawl - tavily | -0.08 [-0.17, 0.00] | too close to call |

With 60 tasks, a difference is called significant only when its 95% CI excludes 0. Rows marked too close to call cannot be resolved by this suite.

## support@5 by category

| category | exa | firecrawl | tavily |
|---|---|---|---|
| factual | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| technical_docs | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 0.92 [0.75, 1.00] |
| fresh | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 1.00 [1.00, 1.00] |
| multi_hop | 0.92 [0.79, 1.00] | 0.42 [0.21, 0.62] | 0.75 [0.54, 0.92] |
| long_tail | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 0.92 [0.75, 1.00] |

Each cell has at most 12 tasks, so these intervals are wide. Changes in `fresh` can reflect the world changing, not only the vendor.

## Judge validation

| comparison | n | Cohen's kappa | raw agreement |
|---|---|---|---|
| gemini-3.1-pro-preview vs gemini-3.5-flash-lite | 180 | 0.48 | 85% |


Round 1 was stratified by category only, and the labeller did not see the judge's rubric. Later rounds are stratified by category and judge verdict, show the rubric, and skip pairs labelled in other rounds. The warning at the top uses the latest round. When one label dominates, chance agreement is high and kappa stays low even with high raw agreement, so both are shown.

| judge | quotes not found in the cited result | hallucination rate |
|---|---|---|
| gemini-3.1-pro-preview | 2 of 172 | 1.2% |
| gemini-3.5-flash-lite | 19 of 168 | 11.3% |

A yes or partial verdict counts only if its quote appears verbatim in the title or text of the result it cites; otherwise it is scored as no.

Order bias: 1 of 30 sampled pairs (3%) changed verdict when the results were shown in reverse order to `gemini-3.1-pro-preview`.

## Threats to validity

- 60 tasks is small: most differences between vendors are within noise.
- One judge family: Gemini judges results that may include Google-indexed content.
- Gold answers can go stale; each task records the date it was verified (`as_of`).
- Free-tier access may differ from paid tiers in ranking, freshness or latency.
- Content is cut to 2000 characters, and each vendor is judged on its default output: vendors that return short snippets give the judge less text to quote (see median chars).
- Cited rank is the result the judge quoted, which is not always the first result that supports the answer.
- The primary judge is a thinking model whose wording can change between runs; judgments are read from the committed cache, never re-run.
- One snapshot in time: results change as indexes and the web change.
