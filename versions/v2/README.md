# Unbounded spread in perfect-code repair costs, answering Paleta's question

**Authors:** Haobo Ma, Wenlin Zhang

We answer the unboundedness clause of Paleta's Problem 57 (arXiv:2611.41121v1, §6, p. 19) by constructing connected, fully edge-repairable quartic graphs on 5k vertices with spread 2k−2 for every integer k≥1. A code selecting one vertex per triangle can be repaired by changing at most one choice, whereas a failure incident to a code of connecting vertices forces replacement of the entire code. In each degree d≥4 the construction attains the maximum spread permitted by Paleta's regular-graph bounds at every order divisible by d+1.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25325035](https://doi.org/10.5281/zenodo.25325035)
- Concept DOI: [https://doi.org/10.5281/zenodo.25325034](https://doi.org/10.5281/zenodo.25325034)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [paleta-2026-problem-57-unbounded-repair-spread](https://mathesis-omega-research.apps.chrono-ai.fun/papers/paleta-2026-problem-57-unbounded-repair-spread?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Unbounded spread in perfect-code repair costs, answering Paleta's question. Mathesis, version 2. https://doi.org/10.5281/zenodo.25325035

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |
| Proposition (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/4187b86801a4b743919648277e56bdce6f006bc7/D5/S3/Combinatorics/Graph/Domination/PaletaRepairSpread.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
