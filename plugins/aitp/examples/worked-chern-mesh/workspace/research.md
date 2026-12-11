# Research Programme: Lattice Topological Diagnostics

This root note is the top of the worked AITP backbone. It tracks the active
direction, connections, uncommitted seeds and standing agreements; each topic's
`research.md` owns its scientific argument, evidence and next steps.
See [the folder map](README.md) and [shared knowledge index](knowledge/index.md).

## 1. Reliable discrete topological invariants on finite grids

The overarching question is when discrete Brillouin-zone and real-space estimators
preserve the continuum topological integer without requiring prohibitive grids.

| Topic | What it currently implies for the direction |
| --- | --- |
| [Chern-number mesh convergence](chern-mesh-convergence/research.md), with its [disorder/Bott branch](chern-mesh-convergence/branch-disorder-bott/research.md) | Naive finite-difference curvature fails on a single gauge patch ($C_{\text{naive}} = 0$ at $m=-1.0$). FHS plaquettes recover exact integers ($C_{\text{FHS}} = -1$ at $N=6$ deep in the phase), but near the $\Gamma$ gap closing ($\delta = m+2 > 0$) a coarse half-shifted mesh returns the wrong integer $C_{\text{FHS}} = 0$ up to $N=16$ at $\delta=0.01$. Requiring $\max_p |\Phi_p| < 0.25\pi$ and $\Delta k / |\delta| \lesssim 1$ detects aliasing before phase boundaries are misclassified. Disordered real-space extension remains open in the child branch. |

## Connections between topics

- **Mesh resolution to real-space disorder.** Once disorder breaks translation
  symmetry in the [Bott-index branch](chern-mesh-convergence/branch-disorder-bott/research.md),
  reciprocal-space plaquette flux $\Phi_{\max}$ is replaced by projector-commutator
  norm and spectral-gap checks; the clean-limit $\Delta k / |\delta|$ scaling fixes
  the disorder-free baseline.

## Seeds

- **Interacting Green-function winding on coarse Matsubara/k meshes** *(exploratory
  seed; not yet opened as a topic)*. Does the single-plaquette $\pi$ branch-cut
  aliasing of the QWZ model have a direct analogue in frequency-momentum three-form
  integrals $N_3[G]$ near a correlation-driven gap minimum? Missing: a minimal
  two-orbital Hatsugai–Kohmoto or DMFT toy model to test whether frequency-mesh
  pinning creates an analogous jump.

## Standing agreements

- Read-only verification runs of local standard-library Python scripts in
  `chern-mesh-convergence/code/` are authorized without re-asking.
- For remote/multi-machine sync: read-only status checks (`git status`, checking
  whether external large-data manifests are populated) proceed automatically;
  `git push` and external cloud uploads/deletes always wait for researcher approval.

## Current work

- **Chern mesh convergence → [owning topic](chern-mesh-convergence/research.md)** —
  clean-limit QWZ study complete with [distilled aliasing check](chern-mesh-convergence/skills/diagnosing-berry-mesh-aliasing/SKILL.example.md);
  next open thread lives in the [disorder/Bott child branch](chern-mesh-convergence/branch-disorder-bott/research.md).
