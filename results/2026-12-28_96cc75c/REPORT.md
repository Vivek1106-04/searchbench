# searchbench report: 2026-12-28_96cc75c

> **Warning: judge agreement with human labels is below 0.6 (no human labels).** Treat support@5 differences as provisional. See Judge validation.

60 tasks, 3 vendors, k = 5, content cut to 2000 characters. Primary judge `gemini-3.1-pro-preview`, second judge `gemini-3.5-flash-lite`. 95% CIs by bootstrap over tasks.

## Headline

| vendor | support@5 | domain_hit@5 | cited rank (n) | p50 ms | p95 ms | USD / query | error rate | median chars |
|---|---|---|---|---|---|---|---|---|
| exa | 0.98 [0.96, 1.00] | 0.88 [0.80, 0.95] | 2.27 (60) | 324 | 496 | 0.0070 | 0.0% | 591 |
| firecrawl | 0.89 [0.82, 0.96] | 0.80 [0.70, 0.90] | 2.18 (56) | 1149 | 2241 | 0.0076 | 0.0% | 158 |
| tavily | 0.88 [0.80, 0.94] | 0.33 [0.22, 0.45] | 2.31 (55) | 672 | 1023 | 0.0080 | 0.0% | 866 |

![cost vs support](cost_vs_support.png)

## Pairwise support@5 (paired bootstrap)

| comparison | difference | verdict |
|---|---|---|
| exa - firecrawl | 0.09 [0.03, 0.17] | significant |
| exa - tavily | 0.11 [0.04, 0.18] | significant |
| firecrawl - tavily | 0.02 [-0.07, 0.10] | too close to call |

With 60 tasks, a difference is called significant only when its 95% CI excludes 0. Rows marked too close to call cannot be resolved by this suite.

## support@5 by category

| category | exa | firecrawl | tavily |
|---|---|---|---|
| factual | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] |
| technical_docs | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 0.92 [0.75, 1.00] |
| fresh | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 1.00 [1.00, 1.00] |
| multi_hop | 0.92 [0.79, 1.00] | 0.71 [0.54, 0.88] | 0.46 [0.25, 0.67] |
| long_tail | 1.00 [1.00, 1.00] | 0.92 [0.75, 1.00] | 1.00 [1.00, 1.00] |

Each cell has at most 12 tasks, so these intervals are wide. Changes in `fresh` can reflect the world changing, not only the vendor.

## Judge validation

| comparison | n | Cohen's kappa | raw agreement |
|---|---|---|---|
| gemini-3.1-pro-preview vs gemini-3.5-flash-lite | 180 | 0.42 | 84% |


Round 1 was stratified by category only, and the labeller did not see the judge's rubric. Later rounds are stratified by category and judge verdict, show the rubric, and skip pairs labelled in other rounds. The warning at the top uses the latest round. When one label dominates, chance agreement is high and kappa stays low even with high raw agreement, so both are shown.

| judge | quotes not found in the cited result | hallucination rate |
|---|---|---|
| gemini-3.1-pro-preview | 2 of 173 | 1.2% |
| gemini-3.5-flash-lite | 20 of 174 | 11.5% |

A yes or partial verdict counts only if its quote appears verbatim in the title or text of the result it cites; otherwise it is scored as no.

Order bias: 0 of 30 sampled pairs (0%) changed verdict when the results were shown in reverse order to `gemini-3.1-pro-preview`.

## Threats to validity

- 60 tasks is small: most differences between vendors are within noise.
- One judge family: Gemini judges results that may include Google-indexed content.
- Gold answers can go stale; each task records the date it was verified (`as_of`).
- Free-tier access may differ from paid tiers in ranking, freshness or latency.
- Content is cut to 2000 characters, and each vendor is judged on its default output: vendors that return short snippets give the judge less text to quote (see median chars).
- Cited rank is the result the judge quoted, which is not always the first result that supports the answer.
- The primary judge is a thinking model whose wording can change between runs; judgments are read from the committed cache, never re-run.
- One snapshot in time: results change as indexes and the web change.
