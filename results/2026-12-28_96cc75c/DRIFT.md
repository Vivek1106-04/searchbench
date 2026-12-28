# Drift: 2026-12-21_538e0f4 -> 2026-12-28_96cc75c

| vendor | tasks | n | support@5 change | flagged | yes <-> no flips |
|---|---|---|---|---|---|
| exa | other | 48 | +0.01 [-0.03, +0.06] | no | web_v1_016 (no -> yes) |
| exa | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |
| firecrawl | other | 48 | +0.22 [+0.09, +0.35] | yes | web_v1_002 (no -> yes), web_v1_013 (no -> yes), web_v1_015 (no -> yes), web_v1_016 (yes -> no), web_v1_017 (no -> yes), web_v1_019 (no -> yes), web_v1_022 (no -> yes), web_v1_024 (no -> yes), web_v1_041 (no -> yes), web_v1_053 (no -> yes), web_v1_060 (no -> yes) |
| firecrawl | fresh | 12 | +0.21 [-0.12, +0.50] | no | web_v1_031 (yes -> no), web_v1_034 (no -> yes), web_v1_035 (no -> yes), web_v1_036 (no -> yes) |
| tavily | other | 48 | -0.02 [-0.10, +0.06] | no | web_v1_015 (yes -> no), web_v1_039 (yes -> no), web_v1_058 (no -> yes) |
| tavily | fresh | 12 | +0.00 [+0.00, +0.00] | no | - |

A vendor is flagged when the 95% paired bootstrap CI of the change excludes 0. `fresh` tasks are reported separately: drift there may be the world changing (new releases, edited pages), not the vendor.

