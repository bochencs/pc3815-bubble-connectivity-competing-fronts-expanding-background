# AI Trajectory — PC-3815

- **Problem**: [PC-3815](https://openrsi.foundation/openrsi-physics/#commons/p/PC-003815) (*Bubble connectivity and competing fronts on an expanding background*)
- **Model**: `GPT-6 series (xhigh)`
- **Author / Attribution**: Bo Chen (`bochencs`), University of Hong Kong
- **Sanitized Chronological Log**: [`trace/session_trace.jsonl`](trace/session_trace.jsonl)
- **Event Count**: 70 chronological UTC events across 3 sessions (36 tool calls, 33 tool outputs, 1 assistant note)
- **UTC Time Span**: `2026-12-20T04:18:51.919Z` to `2026-12-20T07:24:05.926Z`

## Summary of Recorded Work

1. **General thermal-history computability & separation**: Proved two-sided finite percolation criteria terminating on both strict sides for general effective thermal histories (§§2–3) and explicit nonoverlapping rigorous false-fraction separations at fixed smooth temperature laws (< 0.00000287 vs > 0.00413, and < 0.672 with four pulses; §4).
2. **Correlated moving-front conversion & sharp next-order asymptotics**: Analyzed joint primary/secondary conversion retaining the random eligible volume (showing mean-volume substitution can reverse completion decisions) and proved the exact large-time exponent with matching upper/lower next-order correction (`PROOF.md`, `CORRECTION.md`).
3. **Certified verification & paired simulations**: Verified all §4 and §5–7 interval endpoints in 192-bit Arb (`check.py`), executed 1,024 matched triples across four box sizes in C++17 (`winding.cpp` → `winding-{8,12,16,24}.csv`, verified via `summarize.py` with simultaneous Bonferroni coverage >= 96.66%), and compiled the 18-page manuscript `output/pdf/PC3815.pdf`.
