# Real-Space Bott Index Under Disorder

**Parent topic:** [Chern-number mesh convergence](../research.md)

**Question:** When random onsite disorder $W \ne 0$ breaks translation symmetry in the QWZ model, what real-space criterion replaces the clean-limit $\max_p |\Phi_p| < 0.25\,\pi$ and $\Delta k \lesssim |\delta|/v_F$ bounds so that the finite-size Bott index does not misclassify an Anderson-insulator transition?

**Scope & constraints:** Open- or periodic-boundary $L \times L$ real-space QWZ Hamiltonian with uncorrelated onsite disorder $V_i \in [-W/2, W/2]$. Clean-limit reciprocal-space plaquette checks stay in the [parent note](../research.md).

**Current answer (at true strength):** Open — no disordered numerical runs have been executed yet. From the parent clean-limit bound, a minimal system size $L \gtrsim 2\pi v_F / |\delta|$ is a necessary baseline before disorder is added, because a clean periodic torus with $L < 32$ already exhibits half-shifted plaquette aliasing at $\delta = 0.01$.

**Decisive gap:** Establish whether the norm of the commutator $\|[P X P, P Y P]\|$ or the minimum singular value of the unitary Bott matrix $U_x U_y U_x^\dagger U_y^\dagger$ provides a sharp finite-size failure alarm analogous to $\Phi_{\max} \to \pi$.

---

## Current work

- **Define Bott-index benchmark & minimal disorder sweep — open · 2026-12-10.**
  Next: Construct a small $L \in \{12, 16, 24\}$ exact-diagonalization script in `code/` (outside the clean `fhs_chern.py` script) comparing clean $W=0$ against moderate disorder near $m=-1.95$ before choosing a large-$L$ campaign.

---

## Relationship to parent

- **Agreed branch (2026-12-10):** Opened as an independent child branch because real-space diagonalization replaces momentum-space plaquettes and introduces a separate cost/scaling regime ($O(L^6)$ dense ED).
- **Upstream contribution:** Supplies the disordered-phase boundary validity criteria back to the [root programme](../../research.md); the parent owns only the clean-limit baseline and a pointer entry.
