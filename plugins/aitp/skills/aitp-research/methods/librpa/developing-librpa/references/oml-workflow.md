# Use Oh My LibRPA with a specific calculation

Use this for input preparation, a producer/reader audit or run diagnosis.
[Oh My LibRPA (OML)](https://github.com/AroundPeking/oh-my-LibRPA/tree/e829ec81ad78fd0293ab321f89360bd349d95da6)
supplies recipes and checks. Its [entry](https://github.com/AroundPeking/oh-my-LibRPA/blob/e829ec81ad78fd0293ab321f89360bd349d95da6/skills/oh-my-librpa/SKILL.md)
targets AroundPeking's ABACUS and LibRPA `master_ghj` branches. Identify
the requested branch, actual commits, build features, executables and hashes.
For a frozen run keep the old software and inputs. For an upstream port use
the target parser and compiled caller. Keep the researcher's agreed controls.

## Pick the case before writing inputs

- Identify the producer from the actual export and run log. ABACUS and
  FHI-aims require different preparation. Do not run ABACUS preprocessing on
  aims files. A stray `geometry.in` or `control.in` can select OML's aims
  validator. Inspect mixed directories without deleting evidence.
- For GW, choose an isolated system, sparse supercell or ordinary solid,
  then the dimensionality and applicable gapped or metallic starting point.
  Use `skills/oml-index/SKILL.md` to find the specific recipe. Check the PBE
  occupation pattern, gap and smearing before applying a preset. A nominal
  zero from incomplete sampling leaves this choice unresolved.
- For QSGW or cRPA, start with the relevant producer and system, then follow
  the [QSGW](https://github.com/AroundPeking/oh-my-LibRPA/tree/main/skills/qsgw)
  or [cRPA](https://github.com/AroundPeking/oh-my-LibRPA/tree/main/skills/crpa)
  instructions and the target driver's own guide. Check the differences below.
- For RPA distinguish total energy, sum-over-states and Delta-Sternheimer
  work. For excitons identify the ABACUS or standalone LibBSE consumer and
  check its actual screening format. A 2D RPA benchmark cannot validate GW
  or BSE. OML presets and registered profiles have limited revisions and scope.
- [Resolve basis assets](materials-database.md#match-the-basis) first.
  Record per-species valence, shell multiplicities, physical AO and auxiliary
  dimensions. Count spatial AOs as the sum of radial multiplicities times
  `2l+1` over atoms and channels. Account for spinors separately. Verify
  SCF and path state counts, both velocity axes and the full AO dimension.
  A full-basis preset does not set the state cutoff for a truncation study.

## Materialize and check a case

Use the OML repository root for `OML`, an empty or new directory for `CASE`,
and the target LibRPA clone and commit for `LIBRPA` and `REV`. This example
uses a **3D gapped ABACUS G0W0 case**. Change the route for other systems.
For an existing case skip materialization entirely.

```bash
S="$OML/skills/oh-my-librpa"
bash "$S/scripts/materialize_gw_template.sh" --case-dir "$CASE" \
  --system-type solid --leaf gw-solid-insulator-3d
```

Inspect the generated files and `.oh-my-librpa-route.env`. Replace template
structure, mesh, species, band count and automation paths with the actual case.
Check overrides against the driver. If the vocabulary snapshot differs, run
the following in a new scratch directory and inspect the selected parser
as well, including any local edits. Extraction only sees the committed ref.

```bash
python3 "$OML/scripts/extract_librpa_keys.py" --repo "$LIBRPA" \
  --ref "$REV" --out "$SCRATCH/keys"
```

For the fork's reader-v1 export, check `out_librpa_reader_version 1`,
`version_coul_reader = 1`, `version_lri_reader = 1` and actual file prefixes.
In the reviewed drivers `input_preset = abacus-legacy` maps names such as
`stru_out`, `band_out` and `KS_eigenvector`. The `abacus` preset instead uses
`stru_out.txt`, `band_out.txt` and `KS_wfc_`. Check `DriverParams::apply_input_preset`
and explicit overrides, including the v1 Coulomb and Cs prefixes.

Keep the SCF response mesh, the optional full-grid optical bundle and the
independent path exports separate. Verify cell, vacuum, k order, weights,
energy origin, occupations, basis, spin conventions and symmetry metadata.
For shrink, check both basis maps, required full/shrunk Cs, sinvS transforms,
Coulomb dimensions and `use_shrink_chi` on the executed route. Follow the
[solid calculation rule](../SKILL.md#solid-calculations-require-band-paths).
Reusing a path from another cell can shift the continuation argument.

For a matching ABACUS case use the bundled shell checker and the Python
validator. The shell uses `2D`, Python uses `2d`. This example assumes spatial
symmetry and no SOC. Set the real values and select `input` before production
or `pre_librpa` after export. With a configured OML MCP client the corresponding
read-only tool is `validate_case`.

```bash
bash "$S/scripts/check_consistency.sh" "$CASE" --mode gw --system-type solid
(cd "$OML" && python3 - "$CASE" input <<'PY'
import json, sys
from oml_mcp.validators import validate_case
r = validate_case(sys.argv[1], task="gw", system_type="solid",
                  use_symmetry=True, soc=False, stage=sys.argv[2])
print(json.dumps(r.to_dict(), indent=2))
sys.exit(0 if r.accepted else 1)
PY
)
```

Use an absolute case path. Read the profile, failures, warnings and skipped
checks. Use the matching stage and task. If OML is unavailable, check the
same inputs directly and report what remains unverified. Never declare an
unrun check successful.

## Cases where a template needs changes

- The reviewed generic [validator](https://github.com/AroundPeking/oh-my-LibRPA/blob/e829ec81ad78fd0293ab321f89360bd349d95da6/oml_mcp/validators.py#L350-L367)
  checks G0W0 or RPA. A task mismatch on QSGW or standalone cRPA is a coverage
  gap. Never rename the task to satisfy the checker. Use the task-specific
  review. Set `DIM` to `2d` or `3d` as appropriate. From the OML root run
  `python3 scripts/verify_librpa_input.py --librpa-in "$CASE/librpa.in" --dimension "$DIM"`
  for applicable static checks. Validate the actual files separately.
- The periodic base has `use_soc = 0` and enables EXX and GW symmetry.
  For 2D SOC verify spinor ordering, the full mesh, allowed symmetry, vacuum,
  Coulomb truncation and the dielectric model. Do not silently change the
  physics to make a template fit. The reviewed QSGW Hartree feedback requires
  a 3D interaction. Strict 2D needs a separate decision.
- At [this driver revision](https://github.com/AroundPeking/LibRPA/blob/369a5f21c543fa0cc8898a8480ef7a748936a6a5/driver/inputfile.cpp#L329-L452)
  set `use_kpara_scf_eigvec = f` for QSGW, standalone cRPA and coupled cRPA.
  The periodic GW template enables it. For QSGW verify full Vxc, the Hartree
  feedback choice, H/S/r exports and velocity mode. For cRPA distinguish
  analysis only, standalone screening and U evaluated alongside GW. Specify
  the interaction frame and excluded transitions. Standalone screening
  needs full Coulomb for both epsilon and Wc. The older 3D GW static check
  can reject this valid case. Preserve the GW Coulomb treatment for coupled
  calculations. See [numerical paths](architecture.md#numerical-paths-and-controls).
- Some historical shrink checks demand `ABFS_ORBITAL`. Inspect how the
  auxiliary basis was actually generated. Attaching a legacy file to an
  on-the-fly calculation changes its provenance. Identify the incompatible
  check and verify equivalent evidence on the intended route.

## QSGW and cRPA

Use the [QSGW driver guide](https://github.com/AroundPeking/LibRPA/blob/369a5f21c543fa0cc8898a8480ef7a748936a6a5/docs/user_guide/qsgw.md)
and [cRPA driver guide](https://github.com/AroundPeking/LibRPA/blob/369a5f21c543fa0cc8898a8480ef7a748936a6a5/docs/user_guide/crpa.md)
with the [parser](https://github.com/AroundPeking/LibRPA/blob/369a5f21c543fa0cc8898a8480ef7a748936a6a5/driver/inputfile.cpp).
Check the requested revision. For example, older prose still suggests optical
option 6. This parser rejects it. The worked
[QSGW](https://github.com/bhjia-phys/oh-my-LibRPA/blob/50e8ca1163e0331d987108d57195b3a083a8894c/skills/qsgw/SKILL.md)
and [cRPA](https://github.com/bhjia-phys/oh-my-LibRPA/blob/50e8ca1163e0331d987108d57195b3a083a8894c/skills/crpa/SKILL.md)
examples and preset fixes are in [OML PR 3](https://github.com/AroundPeking/oh-my-LibRPA/pull/3).
Check inclusion in the installed version before relying on those overrides.

- **QSGW.** The starting matrix must be full Vxc. For ABACUS `out_mat_xc`
  check the KS state basis and complex Ry even with a `_nao` suffix. A
  matching path needs its own full Vxc and states. Hartree feedback defaults
  on and needs a dedicated bare q=0 metric with G=0 removed and both physical
  lattice endpoints for Cs. The first update starts with zero density
  difference. Check at least the next update to exercise feedback. For wings
  select `current_hr` or `rotate_reference` with the matching inputs.
  Check the effective mixer, maximum eigenvalue change in eV, residual in Ha,
  charge and solver status. Step N in `qsgw_qp.csv` uses entering state N−1.
  The static `QSGW_band_spin_S_N.dat` represents the updated state.
- **cRPA.** Use matching overlap and species order for `crpa_analysis_only`.
  Choose B for the parent projector frame and A for the excluded response.
  Align absolute Hartree windows with the actual KS energy origin or use
  zero-based band lists. The weighted mode uses the output frame and drops
  explicit A selectors. For screening check [the full conditions](https://github.com/AroundPeking/LibRPA/blob/369a5f21c543fa0cc8898a8480ef7a748936a6a5/src/core/crpa_task.cpp#L94-L121),
  including LibRI, native minimax, all loaded bands, shrink transforms and
  compatible optics. Preserve spin pair, ordered tensor indices, frame and
  units. Check continuation diagnostics for U(0) separately from U at the
  first positive frequency.
- **Coupled U.** Keep the GW task and set `crpa_enabled = true`. A live P0
  is required. Check the state directories, interval and final evaluation.
  With QSGW specify whether the local frame is rebuilt or transported.
  Preserve the tracking companion on restart. Neither the same band indices
  nor the same projector algorithm guarantees identical orbitals.

## Before submission and after a run

Resolve applicable failures before submission. For an authorized run inspect
the actual host, partition, memory, rank placement, OpenMP and BLAS threading,
and check for existing jobs. OML's `intake_preflight.sh` can contact a host.
Use it only for the intended environment. A case audit needs no submission.

For failure diagnosis, `ingest_case` identifies files, `plan_case` lays out
supported stages and `inspect_reader_v1` checks payload bounds. Use
`run_diagnostic_battery`, `inspect_coulomb_matrix`,
`inspect_grid_coulomb_consistency` or `inspect_sternheimer_comparison`
when the corresponding data exist. Trace the first failed stage. Check SCF
convergence, output freshness, payload completeness, finite matrix values,
rank failures, program termination and requested spectra separately. Compare
matched k points, spins and physical band numbers with a common energy zero.
A scheduler exit, a diagnostic score and a converged observable answer
different questions. Keep any [archive proposal](materials-database.md#prepare-a-contribution)
separate from the result.
