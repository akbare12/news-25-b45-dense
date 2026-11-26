# The World in One Day — Wednesday 25 November 2026

[![News](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b45-dense/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b45-dense/reward.svg)](https://make.fun/bounty/news-image-20261125)

A dense newspaper front page summing up Wednesday 25 November 2026 in one
image: 50 stories across 10 regions. The hero trio is the US tariff plan for
14 trading partners (China +20%), the AI chip selloff that sent Seoul's Kospi
down 6.16% to 4,697.51, and Shenzhou-24 carrying Pakistan's first astronaut,
Muhammad Zeeshan Ali, to China's Tiangong station. Also inside: the Bogor gold
mine flood (9 dead, 17 trapped), the Thanksgiving-eve Nasdaq whipsaw, hot US
inflation, and stories from every region.

## How it works

`gen.py` (build time, Pillow) renders `entry.png` (1024x640, under 1 MiB).
`main.py` (stdlib only: `os`, `shutil`, `sys`) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`, so the grader runs it with no third-party
packages installed.

## Verification

Render with `python3 gen.py` (needs Pillow, build time only), then simulate
the grader: a clean venv without Pillow, a read-only copy of the repo, a
different working directory, and `MAKEFUN_OUTPUT_DIR` pointing at an empty
directory. `python3 main.py` must exit 0 and produce a byte-identical PNG.

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).
