# Drift: 2026-12-01_1b5ac71 -> 2026-12-07_f17f5c0

| vendor | tasks | n | support@5 change | flagged | yes <-> no flips |
|---|---|---|---|---|---|
| exa | other | 48 | -0.01 [-0.03, +0.00] | no | - |
| exa | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |
| firecrawl | other | 48 | +0.00 [-0.10, +0.10] | no | web_v1_016 (no -> yes), web_v1_022 (no -> yes), web_v1_039 (yes -> no), web_v1_052 (no -> yes), web_v1_060 (yes -> no) |
| firecrawl | fresh | 12 | +0.08 [+0.00, +0.25] | no | web_v1_033 (no -> yes) |
| tavily | other | 48 | -0.04 [-0.10, +0.00] | no | web_v1_015 (yes -> no), web_v1_058 (yes -> no) |
| tavily | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |

A vendor is flagged when the 95% paired bootstrap CI of the change excludes 0. `fresh` tasks are reported separately: drift there may be the world changing (new releases, edited pages), not the vendor.

