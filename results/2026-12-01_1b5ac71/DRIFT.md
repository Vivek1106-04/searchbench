# Drift: 2026-11-19_1b8ce7b -> 2026-12-01_1b5ac71

| vendor | tasks | n | support@5 change | flagged | yes <-> no flips |
|---|---|---|---|---|---|
| exa | other | 48 | +0.05 [+0.00, +0.11] | no | web_v1_054 (no -> yes), web_v1_056 (no -> yes) |
| exa | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |
| firecrawl | other | 48 | +0.01 [-0.10, +0.12] | no | web_v1_002 (no -> yes), web_v1_016 (yes -> no), web_v1_019 (no -> yes), web_v1_022 (yes -> no), web_v1_039 (no -> yes), web_v1_052 (yes -> no), web_v1_060 (no -> yes) |
| firecrawl | fresh | 12 | +0.04 [-0.25, +0.33] | no | web_v1_025 (no -> yes), web_v1_028 (no -> yes), web_v1_036 (yes -> no) |
| tavily | other | 48 | +0.06 [-0.01, +0.15] | no | web_v1_002 (no -> yes), web_v1_017 (no -> yes), web_v1_039 (no -> yes) |
| tavily | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |

A vendor is flagged when the 95% paired bootstrap CI of the change excludes 0. `fresh` tasks are reported separately: drift there may be the world changing (new releases, edited pages), not the vendor.

