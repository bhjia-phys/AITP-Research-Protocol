# Worked Example: Lattice Chern-Number Mesh Convergence

This self-contained mini-workspace demonstrates **how AITP works in practice across
multiple sessions** on a concrete condensed-matter question:

> When does the Fukui–Hatsugai–Suzuki (FHS) lattice plaquette Chern number return a
> wrong integer near a band-gap closing, and how can a mesh-convergence diagnostic
> detect it before trusting a phase boundary?

Every number and sign in these notes comes directly from running the zero-dependency
Python script
[`fhs_chern.py`](workspace/chern-mesh-convergence/code/fhs_chern.py).
See [the AITP research-loop flowcharts](https://github.com/bhjia-phys/AITP-Research-Protocol/blob/main/docs/research-loop.md) to trace how
each AITP Skill and subagent acted on these exact files.

## What this example demonstrates

| AITP component | Where to look in this example |
| --- | --- |
| Root backbone (directions, seeds, standing agreement) | [`workspace/research.md`](workspace/research.md) |
| Workspace folder map | [`workspace/README.md`](workspace/README.md) |
| Topic 4-part `research.md` (opening, Current work, account, decisions) | [`workspace/chern-mesh-convergence/research.md`](workspace/chern-mesh-convergence/research.md) |
| Retained failed route (naive finite-difference curvature) | [`workspace/chern-mesh-convergence/research.md#gauge-seam-failure-of-naive-finite-difference-curvature`](workspace/chern-mesh-convergence/research.md#gauge-seam-failure-of-naive-finite-difference-curvature) |
| Supporting derivation | [`workspace/chern-mesh-convergence/notes/dirac-peak-mesh-bound.md`](workspace/chern-mesh-convergence/notes/dirac-peak-mesh-bound.md) |
| Verified run report & external-storage pattern | [`workspace/chern-mesh-convergence/results/mesh-sweep-report.md`](workspace/chern-mesh-convergence/results/mesh-sweep-report.md) |
| Child branch & parent pointer separation | [`workspace/chern-mesh-convergence/branch-disorder-bott/research.md`](workspace/chern-mesh-convergence/branch-disorder-bott/research.md) |
| Shared knowledge index (confirmed atom + provisional research row) | [`workspace/knowledge/index.md`](workspace/knowledge/index.md) |
| Confirmed shared atom | [`workspace/knowledge/atoms/fhs-lattice-berry-plaquette.md`](workspace/knowledge/atoms/fhs-lattice-berry-plaquette.md) |
| Distilled local method (example only; renamed `.example.md` so scanners ignore it) | [`workspace/chern-mesh-convergence/skills/diagnosing-berry-mesh-aliasing/SKILL.example.md`](workspace/chern-mesh-convergence/skills/diagnosing-berry-mesh-aliasing/SKILL.example.md) |

## Reproduce the numbers locally

From this directory:

```sh
python workspace/chern-mesh-convergence/code/fhs_chern.py --demo-naive
python workspace/chern-mesh-convergence/code/fhs_chern.py --sweep
```

Requires Python 3 (standard library only).
