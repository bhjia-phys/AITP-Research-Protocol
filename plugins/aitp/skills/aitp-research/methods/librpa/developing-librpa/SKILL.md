---
name: developing-librpa
description: Develop or review LibRPA numerical code and PRs, trace GW/RPA execution and select meaningful tests. Guide QSGW iterations and cRPA model selection, screening and coupled U. Also use for Oh My LibRPA case checks, LibRPA materials database queries, basis and benchmark reuse, and database contribution preparation. Follow the project's material workflow for production runs.
---

# Develop and verify LibRPA calculations

For research-topic work, use
[aitp-memory](../../../../aitp-memory/SKILL.md), reusing current context.
Choose the relevant entry below. A database query or case check can end there.

- For a record, band comparison, PP/NAO/auxiliary basis, archived inputs
  or a proposed data contribution, use the [materials database guide](references/materials-database.md).
- For QSGW or cRPA, follow the [task guides](references/oml-workflow.md#qsgw-and-crpa).
  Distinguish the state used for a GW update from its output. For U specify
  the local frame, excluded transitions, frequency and spin average.
- For Oh My LibRPA (OML), a producer handoff, an input template or a failed run,
  use the [case workflow](references/oml-workflow.md) with the project's
  material method. Apply [solid band paths](#solid-calculations-require-band-paths)
  to new solid calculations. Neither a lookup nor a check starts a calculation.
- For code, use the steps below and the relevant parts of the
  [architecture guide](references/architecture.md). For a numerical discrepancy,
  [locate the first differing quantity](../README.md#first-divergence-audit).

## Find the active implementation

State the requested change or invariant. Identify the actual checkout, local
edits, target repository and base/head commits. Verify remote tips for current
comparisons. Distinguish `AESM-Group/LibRPA:master`, a contributor's fork and
`AroundPeking/LibRPA:master_ghj`. A local tracking ref, directory name or open
PR cannot establish what upstream includes. For calculations identify the
executed binary, build and dependency sources. Preserve unrelated work.

Before a source change, [check the base and existing worktrees](../../../../aitp-memory/references/source-checkouts.md).
Follow the project's [integration agreement](../../../../aitp-memory/references/source-checkouts.md#integrate-a-tested-change)
after validation.
For a change spanning LibRPA, LibRI and LibComm, check each repository
separately. Distinguish external checkouts from the pinned sources and patches
used by the build. Keep a frozen reproducer separate from the checkout used
to update a PR. For a new MPI or thread layout, reuse compatible source and keep
the run separate.

Read the target's `AGENTS.md`, `CONTRIBUTING.md` and
`docs/develop/develop_tips.md` where present. Use `REVIEW.md` for every review,
including a local one. Check `CHANGELOG.md` for migrations, then trace the
parser, task dispatch, CMake registrations and actual caller. A preset, comment
or old `driver/task_*.cpp` draft can disagree with the compiled path.

## Review and prepare changes for upstream

For an initial review compare the complete change against its actual base.
Read discussion, submitted reviews and inline threads. Check which findings
still apply in the code and dependent stages. Follow
[review and history guidance](references/architecture.md#apply-public-review-requirements-across-a-change)
for later rounds, predecessor PRs and complete-history requests.

For AESM-Group, run `python utilities/check_risk_tier.py --base <actual-base>`
on the candidate commits. The script compares committed revisions and gives
a minimum. Inspect pending edits separately. Raise to H for changes to defaults,
formats, installed files, conventions (including data ownership), or existing
numerical results even when path checks miss them. For example, changing a
k-star weight inside a kernel changes normalization. Give the equation and check
the implementation against it whenever existing computed results change.
Report affected versions, triggering inputs and known error size in the
`Fixed` section of `CHANGELOG.md` for a wrong result.

Use the target PR template and Conventional Commits title. Include the tier
and reason, behavior, evidence beyond CI, reversion and actual agent review
status. Keep private paths and run identifiers out of public drafts. Follow
the current size/design-issue and independent review rules. Preparing a change
does not authorize posting, resolving threads, merging or submitting jobs.

## Keep the change within its purpose

Keep each fix or feature with its tests, justified reference changes and
documentation. Separate independent numerical fixes from features in new PRs.
Preserve an agreed stack, shared defaults and unrelated work. Report
consequential issues outside scope separately. A formatting or cleanup request
leaves the physical approximation intact.

Restore an agreed algorithm without asking again. For a consequential choice
of solver, mixing, continuation, truncation or convergence criterion, use
[human brainstorming](../../../../aitp-human-brainstorming/SKILL.md)
before dependent work unless the researcher has settled or delegated it.
The same formal equation can admit numerically different methods.

## Place the change at the right boundary

- Keep producer presets, file selection, unit decoding and task presentation
  in the driver. Pass data and conventions through the public API. Reserve
  library file access for library-generated restarts and generic format
  helpers such as CSC/ELSI. Avoid new inventory protocols for ordinary inputs.
- Implement public behavior in C first. Use the existing input, compute and
  options headers and caller buffers. Specify shapes, units, layout, rank
  participation, ownership and lifetime. Check direct C inclusion, installed
  headers, C++ and supported Fortran wrappers.
- Keep filenames in driver parameters. Follow [runtime options](references/architecture.md#runtime-option-or-default)
  through initialization, overrides, bindings and documentation. Check every
  task affected by a shared default such as `nfreq`.
- Respect Dataset ownership. Use public setters and getters from the driver.
  Keep QSGW/cRPA assembly in core with thin API adapters, and preserve the
  established G0W0/RPA callers. Reuse math and MPI helpers. Check the
  [active numerical paths](references/architecture.md#numerical-paths-and-controls)
  for dispatch, state invalidation and targeted controls.

## Trace the numerical state before simplifying it

Follow input through conversion, distribution, numerical operation, and output.
Resolve implicated units, spin/occupation normalization, k ordering and weights,
AO versus KS basis, matrix layout, conjugation, and MPI ownership. Inspect the
producer when meaning is ambiguous; a filename suffix does not establish basis.
For a disputed transpose or conjugation, write the component transformation
using the actual stored row/column convention before changing it. Use a complex
control that distinguishes the alternatives; a real matrix can hide the error.
When extending an algorithm, keep distinct numerical implementations in
separate classes behind the existing abstraction. Make fallback construction
and dispatch explicit. Preserve the selected samples, degree, derivatives and
failure policy unless a method change is agreed; test each implementation
directly and retain controls of fallback behavior.

For iteration, identify the immutable reference, live eigenpairs, operators, and
caches. Track what is invalidated and rebuilt after each update. Fixed operator
entries differ from a fixed operator represented in changing eigenstates.
Automatic frequency nodes can change with the spectrum at fixed `nfreq`.

`Matz` in `src/math/matrix_m.h` shares storage on ordinary copy; use its `copy()`
or an independently allocated result when mutation must not reach the input.
Check temporary reference substitutions and their restoration on error paths.
Preserve collective order and propagate a root-only failure before other ranks
enter a dependent collective.
Use the communicator owned by the handler or numerical object throughout its
call graph. If an API accepts independent communicators, a multi-rank world
test alone can miss cross-group reductions; use distinct subgroup inputs when
checking that invariant.
Coordinate stdout with the repository helpers. Use `lib_printf_root` for
shared text and `lib_printf_coll` for rank-specific text only when every
participating rank reaches it. Use `printf_comm_root` or `printf_comm_coll`
on the intended communicator. The collective form gathers and synchronizes.
Check the MPI thread level needed by the actual caller. FUNNELED can cover
main-thread collectives with threaded local work. A worker calling MPI
changes that requirement. Preserve conversions, projections, lifetimes
and communication when removing wrappers.

## Solid calculations require band paths

This section applies when preparing or running a solid-material calculation.
Reviewing a PR, tracing existing data, reproducing a frozen record or testing
a reader on a fixture does not create a new material run. Use the workspace's
material method for input preparation and carry forward its agreed settings.

For solid-material runs in this workflow, include a band path as part of the
calculation, including bounded material pilots. Before any submission, recover
an already agreed path; otherwise ask the researcher which path to use or
search material literature and reliable crystallographic references for the
appropriate path. Check it against the actual phase, lattice orientation,
primitive/supercell and magnetic translation cell. Preserve fractional versus
Cartesian conventions, endpoints and disconnected segments. State the selected
path and its source before running. A clear, compatible researched path does
not require a second approval question.

Prepare both the integration mesh and the path from the same physical DFT
reference. For GW/QSGW, export and stage the matching path eigenvalues,
occupations, coefficients and Vxc, with the path metadata expected by the
executed reader. Enable the actual path calculation and retain direct path
QP energies and QSGW iteration spectra at the requested level. A PBE band
table alone is insufficient; a QP-output switch operates on loaded k points
and does not create a missing path. For a DFT/RPA/cRPA-only study, include the
matching DFT path without adding an unrequested GW task.

Do not submit a solid material calculation while its path or required path
payload is unresolved. Continue independent preparation, but do not silently
downgrade it to a mesh-only material run. Check startup path discovery and
the actual output coverage across path points, spins and requested iterations;
an automatic grid-only fallback is not completion of this workflow. H(R)/S(R)
interpolation may supplement diagnosis and plotting, with its source stated,
but does not replace the requested direct GW/QSGW path calculation.

## Choose evidence that distinguishes the change

Follow the agreed acceptance scope. Before adding a test, identify a plausible
error introduced by the change and why the existing cases would miss it. Reuse
or extend an existing numerical end-to-end case and comparator when it can
distinguish that error. Add a small full calculation for an uncovered producer
or band path when relevant. A bug fix needs a test that fails without it.
Prefer a physical output comparison over a new parser, log, source-text,
invalid-input or error-message suite. When the defect itself concerns restart
integrity, lost data or collective failure, exercise that behavior through the
real path. Respect a narrower agreed test scope and report any remaining gap.
Use a component test for an uncovered numerical or distributed invariant.
Name a new regression for its task, actual producer and material or synthetic
model. Inspect the payload/generator before naming it; ABACUS-format output
from a Python model does not make ABACUS its producer. Put backend requirements
in build metadata rather than a new `_libri` suffix. Rename testcase and
reference paths together and update suite, scripts, CI and documentation while
preserving original payloads. Use `regression_tests/testsuite.xml` with
stored values for a regression. Use `regression_tests/verification/` to
compare multiple runs or recompute from outputs without stored references.
Keep `run_regression.py` as the root runner. Check both users of shared
fixtures. Reject unsupported inputs before use and propagate failures to the
participating ranks.

Avoid tests that duplicate the same failure coverage. When removing an
in-scope test, identify the retained evidence and check callers of its helpers.
Leave unrelated upstream tests intact.

Choose controls that expose the suspected error: asymmetric mixing weights,
more than one update for reference mutation, or nontrivial complex/distributed
data for a changed matrix operation. Compare the relevant trajectory or spectrum;
a stable gap alone can hide errors in other bands. See the
[QSGW worked example](references/qsgw-cleanup.md) for these choices and their limits.

Build the affected targets using the actual CMake configuration. Select tests
from the current registrations and runner help; use a fresh output directory
and matched input, frequency settings, MPI ranks, and threads. A source-only
review needs no build, and a build or options-consistency check establishes no
numerical result. If MPI behavior changes, include representative serial and
multi-rank coverage appropriate to that path.

Preserve the baseline and original references. On a numerical mismatch,
distinguish changed controls, a new-code regression, and baseline variation;
repeat the baseline if needed. Do not replace references or relax tolerances
just to pass. For a bug-driven reference update, retain a control that
distinguishes the old and corrected implementations; explain which reference
quantities change and retain unaffected quantities and gates. Narrowing
acceptance must still cover the requested behavior and
explicitly retain the excluded failure. Once required checks pass, expand them
only for a new change or unresolved concern.

## Integrate and report the reviewed behavior

When delegation is available and authorized, give independent tasks clear
ownership and evidence requirements. Review the integrated diff yourself,
including build registrations, shared defaults, documentation and tests.
Report changed behavior, source locations, remaining limits and the command
with relevant output for each successful check. Keep regression agreement
separate from physical convergence.

Place derivations in `docs/theory/`. Follow the documentation build rules and
keep unpublished theory excluded. Put task guides under their user-guide parent.
For dependent PRs preserve merge order, propagate shared corrections, recheck
the base and combined tree after dependency updates, and keep each diff focused.
After authorized publication read back heads, file sets, descriptions and
CI for the actual revisions. A source fix leaves thread resolution and
maintainer approval separate.

When revising these development instructions, consult the
[Codex/Kimi source study](references/agent-development-patterns.md). It explains
the division between repository rules, task Skills, and executable checks. The
QSGW example demonstrates particular development decisions; source walkthroughs
of this Skill are not independent measurements of agent effectiveness.
