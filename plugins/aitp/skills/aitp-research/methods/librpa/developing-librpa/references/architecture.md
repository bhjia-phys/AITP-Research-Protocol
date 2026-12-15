# LibRPA architecture and change guide

Use the sections implicated by the change. Paths refer to the LibRPA
checkout. The implementation examples were checked against
[AESM-Group master at d6c1f5dc](https://github.com/AESM-Group/LibRPA/tree/d6c1f5dc1a3824e14878739c5c0dc49a8be1f01f).
QSGW, cRPA and periodic Hartree are built there. Confirm the actual target
with `src/CMakeLists.txt`, `driver/CMakeLists.txt` and task dispatch.
Read its `docs/develop/develop_tips.md`, `docs/user_guide/api_usage.md`
and `docs/develop/dataset_format.md` as applicable. Earlier reviews below
explain past choices. Current repository rules govern new changes.

## Find a change through its caller

| Concern | Start reading | Boundary or question to resolve |
| --- | --- | --- |
| Driver input and task dispatch | `driver/main.cpp`, `driver/inputfile.cpp`, `driver/driver.h`, `driver/driver.cpp`, `driver/task.cpp` | `DriverParams` selects files/tasks; `LibrpaOptions` controls library computation. |
| Producer data | `driver/read_data.cpp`, `driver/reader/read_data.cpp`, `driver/reader/reader_basis.cpp`, `driver/reader/reader_eigenvec.cpp`, `driver/reader/reader_coulomb.cpp`, `driver/reader/reader_lri.cpp` | Decode file conventions before API calls. Basis producer presets become explicit convention values. |
| Public API | `include/librpa_input.h`, `include/librpa_compute.h`, `include/librpa_options.h`; `src/api/input.cpp`, `src/api/compute_*.cpp`, `src/api/options.cpp` | Shapes, units, index ranges, rank participation, and ownership are part of the interface. |
| API instance and computed state | `src/api/instance_manager.*`, `src/api/dataset.*`, `src/api/dataset_helper.*`, `src/api/compute_helper.*` | Dataset owns mean fields, grids, distributed descriptors, and computation objects/caches. |
| GW/RPA/EXX physics | `src/core/chi0.*`, `src/core/gw.*`, `src/core/exx.*`, `src/core/epsilon.*`, `src/core/meanfield.*`, `src/core/timefreq.*` | RPA correlation goes through `src/api/compute_rpa.cpp` into `compute_RPA_correlation*` in `epsilon.*`; follow the caller and routing. |
| Matrix and distribution mechanics | `src/math/matrix_m.h`, `src/mpi/base_blacs.*`, `src/mpi/kpoint_blacs_parallel_context.*` | Distinguish local storage from a global matrix and trace communicator/descriptor ownership. |
| QSGW task | `driver/tasks/qsgw.cpp`, `src/api/compute_qsgw.cpp`, `src/core/qsgw/` | Core owns iterations, live/reference state and checkpoints; the API borrows Dataset objects; driver handles inputs and presentation. |
| cRPA task and coupling | `driver/tasks/crpa.cpp`, `src/api/compute_crpa.cpp`, `src/core/crpa_task.*` | Separate local-frame construction, response model, screened interaction and QSGW task coupling; check actual filenames in the branch. |
| Existing validation | `src/test/CMakeLists.txt`, `driver/test/CMakeLists.txt`, `binding/fortran/test/`, `regression_tests/testsuite.xml` | Determine enabled targets and what each case actually measures. |

Trace ordinary single-shot GW through these calls.

```text
driver/main.cpp: MPI -> parse options -> initialize LibRPA -> common input -> task
driver/tasks/g0w0.cpp: task input -> h.build_g0w0_sigma(opts) -> retrieve/output
src/api/librpa.cpp: C++ wrapper -> librpa_build_g0w0_sigma
src/api/compute_g0w0.cpp: Dataset/grid/routing -> chi0, EXX, screened W, Sigma
src/core + src/math + src/mpi: numerical objects and distributed operations
```

Check build registration before reading an old task as the implementation.
`driver/CMakeLists.txt` selects `tasks/qsgw.cpp`; older `task_qsgw*.cpp` files
are not its active sources. `src/CMakeLists.txt` registers the newer
`core/qsgw` task sources and helpers. An old `src/qsgw` path belongs to its dated worked example.

## Public API and lifetime

The ordinary lifecycle is MPI initialization, `librpa_init_global`, handler
creation, options/input setup, compute/retrieve, handler destruction,
`librpa_finalize_global`, then MPI finalization. Consult `include/librpa_global.h`
and `librpa_handler.h` for exceptions such as version queries. Keep the owning
communicator and pointed-to buffers valid for their documented use.

Implement new public behavior in C, then add the C++ interface in
`include/librpa.hpp`/`src/api/librpa.cpp` and the intended Fortran support.
Follow the nearest analogous setter or compute/getter pair, including units,
complex-number representation, index base, collective behavior, and buffer size.
Do not duplicate the physics in wrappers. Check whether the corresponding
existing API is actually exposed in Fortran before assuming parity.

Minye's intended dependency rules keep `src/` independent of the driver and
host program. Core-header access outside core is reserved for API/dataset glue;
`src/interface` wraps external libraries without importing other internal layers.
Concrete input-file reading and producer-specific orchestration belong in the
driver. Generic standard-format readers, including CSC/ELSI decoding, may live
under `src/io`. Public input/computation APIs receive data rather than reading
input files; library-generated restart files are the documented exception.
Reject invalid input directly and propagate MPI failures. Keep coverage tied
to the behavior under change, including a restart that silently mixes runs
or a rank that misses a collective. See [numerical paths](#numerical-paths-and-controls).

For QSGW/cRPA, numerical tasks live in core and borrow
API-owned mean-field/response objects through small adapters. Existing G0W0/RPA
assembly, Dataset and output helpers remain in their established locations.
Extending a new peer task does not require migrating the existing G0W0 workflow.
Check the actual owner when invalidating a cache or temporarily substituting
reference eigenvectors. A historical driver prototype is not authority to add
direct handler mutation in a new driver implementation.

## Apply public review requirements across a change

Use the target's [review guide](https://github.com/AESM-Group/LibRPA/blob/d6c1f5dc1a3824e14878739c5c0dc49a8be1f01f/REVIEW.md),
[development rules](https://github.com/AESM-Group/LibRPA/blob/d6c1f5dc1a3824e14878739c5c0dc49a8be1f01f/docs/develop/develop_tips.md)
and [PR template](https://github.com/AESM-Group/LibRPA/blob/d6c1f5dc1a3824e14878739c5c0dc49a8be1f01f/.github/pull_request_template.md).
At this revision begin with the counts of Important findings and Nits (at most
three Nits). For each error class give the active file and line, trigger,
consequence and remedy. Mark pre-existing defects and conditional risks.
Check analogous paths. Skip formatter noise and commentary on fixture or
third-party contents. Do not repeat existing threads. After round two review
only the delta, open findings and affected callers. After round three stop
the agent loop for author/maintainer review, without implying approval.

Split or justify over 1,000 added production lines in a PR. More than 3,000
added lines across the complete work calls for a design issue first. Check
the current exclusions and actual base. Planning an issue leaves publication
to an authorized action. H requires independent area-owner review. An agent
review is advisory. In a branch comparison check the behavior and public
contract on each side, including upstream fixes missing from a fork.

Read the discussion, submitted reviews and inline threads as well as the diff.
Compare the reviewed change with upstream and each declared predecessor. A
comment on a shared API, fixture or algorithm also matters to dependent stages;
an unresolved thread may already have its source correction. Verify that
correction rather than treating thread state as a numerical verdict.
When the request covers all submitted work, enumerate the author's open and
closed PRs, including the earlier upstream/fork, and finish pagination. Search
text is useful for discovery but can omit a PR whose title uses another method
name. Distinguish maintainer requirements, bot findings, author explanations
and a notice that no review ran. Assess each against the current source; do not
revive removed prototypes or equate a merged PR with a resolved defect.

The [API review on #70](https://github.com/AESM-Group/LibRPA/pull/70#discussion_r4360014222)
requires one responsibility-based public surface: inputs/setters in
`librpa_input.h`, computations/result access in `librpa_compute.h`, options in
`librpa_options.h`. Keep numerical definitions visible to C callers, with
complex packing, dimensions, rank participation, pointer lifetime and deletion
specified. Prefer existing caller-owned output buffers; if a concrete owning
result is needed, define its public layout rather than hiding it behind an
unrelated feature header. Distinguish an intentionally opaque task/handler from
a concrete result. Check direct C/C++ inclusion, wrappers and the installed
header list when moving declarations. Do not duplicate types to escape a
header dependency cycle.

The [Padé review](https://github.com/AESM-Group/LibRPA/pull/70#discussion_r4360014237)
distinguishes barycentric rational interpolation from Thiele continued
fractions. Each algorithm gets its own implementation behind `AnalyCont`;
fallback is explicit composition. A source refactor preserves selected nodes,
rational degree, derivatives and fallback trigger policy. Direct analytic tests
of each algorithm and tests of dispatch answer different questions. Passing a
sample fit does not establish real-axis accuracy or causality.

The [fixture review](https://github.com/AESM-Group/LibRPA/pull/70#discussion_r4360014232)
requires task/producer/system-or-model names. Inspect archived structure and
the actual generator before saying a misleading name is a material change.
A NumPy/SciPy four-state model written in ABACUS format remains a synthetic
Python-generated model. Backend requirements belong in suite build metadata;
new names omit `_libri`. Rename testcase and references together, then update
all fixture users, preserving payloads and numerical tolerances. The resolved
[BN/AlAs discussion](https://github.com/AESM-Group/LibRPA/pull/69#discussion_r4343494302)
shows why a directory label alone cannot establish the material's identity.

The [documentation and verification requests on #67](https://github.com/AESM-Group/LibRPA/pull/67#pullrequestreview-5595284726)
put theory in source-only `docs/theory`, excluded from Sphinx until ready for
publication. Keep task guides below the existing driver/user-guide parent.
Keep only `run_regression.py` at the regression root; companion numerical
verification scripts belong in a subdirectory, with fixture-root and CI
commands adjusted together.

The [scope review](https://github.com/AESM-Group/LibRPA/pull/70#pullrequestreview-5628867342)
asks future submissions to separate a feature from unrelated fixes, while
keeping relevant tests, reference updates and documentation with each change.
Apply this when choosing a new PR scope; preserve an already agreed dependent
stack unless changing it is authorized. After predecessor merges, update the
next stage against the new master without reintroducing its prerequisite diff.
After a squash merge, compare the merged source with the reviewed predecessor:
different commit ancestry alone does not identify a new numerical change.
Preserve maintainer edits in that comparison when carrying the next stage
forward, then verify its focused diff and the combined tree. A merge strategy
that favors the local side can silently drop those edits even without conflicts.
Read back published descriptions and focused file sets. Fixing code is distinct
from obtaining maintainer approval; do not infer permission to close review
threads or merge a PR.

### Earlier QSGW comments: check the convention before accepting the suggestion

The earlier reviews in
[minyez/LibRPA #6](https://github.com/minyez/LibRPA/pull/6) and
[#7](https://github.com/minyez/LibRPA/pull/7) contain bot findings, not new
maintainer policy. They expose several checks that remain useful after source
reorganization:

- [Occupation scaling](https://github.com/minyez/LibRPA/pull/7#discussion_r3643671245):
  recover the stored k weight and spin degeneracy before writing physical
  occupations. With the reviewed uniform-grid convention, the writer multiplies
  stored weights by the number of k points, not additionally by the number of
  independent spin channels. Check a fully occupied collinear channel and the
  total electron count; do not transplant that factor to a different weighting
  convention.
- [Complex rotation](https://github.com/minyez/LibRPA/pull/6#discussion_r3543241359):
  a nearby adjoint is not evidence that every transpose must conjugate. If
  columns of `U` expand new states in the old basis and stored coefficient rows
  are `C[n, mu]`, then `C_new = U^T C_ref`, while operator matrices transform
  as `U^dagger O U`. Recover these definitions from the actual reader and
  eigensolver. Exercise a genuinely complex rotation and an independent
  reconstruction; real-valued cases cannot decide between the two.
- [MPI support](https://github.com/minyez/LibRPA/pull/7#discussion_r3643671280):
  the distributed-matrix test exercises main-thread collectives, so requiring
  MULTIPLE needlessly rejects a FUNNELED implementation. Request and check the
  minimum required by that test. The
  [MPI thread contract](https://docs.open-mpi.org/en/v5.0.0/man-openmpi/man3/MPI_Init_thread.3.html)
  permits `provided < required`; checking the return remains necessary.
  A successful run on a MULTIPLE-capable runtime alone does not exercise this
  portability issue. This conclusion does not lower requirements of threaded
  production communication.
- [Task-name normalization](https://github.com/minyez/LibRPA/pull/7#discussion_r3643671303):
  trace parsing, dispatch and parameter reporting together. An accepted spelling
  should describe the same selected behavior at each boundary. Reuse the
  existing normalization; this does not justify a separate log-format suite.
- [Direct standard includes](https://github.com/minyez/LibRPA/pull/6#discussion_r3543241259)
  and [string facilities](https://github.com/minyez/LibRPA/pull/6#discussion_r3543241305):
  include the declaring standard header in changed translation units rather
  than relying on transitive includes. If the reviewed file was removed, inspect
  its active replacement instead of restoring it.
- [Diagnostic output](https://github.com/minyez/LibRPA/pull/6#discussion_r3543241332)
  and [directory creation](https://github.com/minyez/LibRPA/pull/6#discussion_r3543241389):
  use the existing output-level/rank controls and filesystem helper. A suggestion
  to add an environment variable is one proposed remedy, not a requirement;
  avoid a second logging switch or shell command when the existing facility
  already supplies the behavior.

These are conditional checks of active code. A request to review LibRPA source
does not require editing obsolete PR branches or a separate workflow plugin.
Producer identity should be established from its export/generator and explicit
input conventions, not inferred from one shared filename or from the absence
of another producer's marker.

## Runtime option or default

First determine whether the value is driver policy or library computation.

| Kind of change | Locations to inspect or update as needed |
| --- | --- |
| Driver filename, producer selection, task-only control | `DriverParams` in `driver/driver.h`; constructor/format in `driver/driver.cpp`; parse/validation in `driver/inputfile.cpp`; reader/task caller. |
| Shared numerical option | `include/librpa_options.h`; initializer in `src/api/options.cpp`; driver parsing/formatting if exposed; `LibrpaOptions_c`, high-level `LibrpaOptions`, and `sync_opts` in `binding/fortran/librpa_f03.f90`. |
| New public enum | `include/librpa_enums.h`, conversions, wrappers and `parse_c_field_kind` in `utilities/check_librpa_options.py` for a new options field type. |
| Runtime documentation | Doxygen on the owning field in `driver/driver.h` or `include/librpa_options.h`; grouping in `docs/user_guide/runtime_parameters.yml`. |

A field addition requires matching C/Fortran layout and synchronization. A
default-only edit normally changes the initializer and default documentation;
it does not require adding fields or inventing a C++ options structure.
`librpa_init_options` sets `nfreq = 16` in the reviewed tree. Its `tfgrids_type`
starts `UNSET`; the driver selects minimax when omitted. Thus omitting an option
in a driver input is not always equivalent to an unconfigured library call.

Use the existing checker after affected option/documentation edits:

```bash
python3 utilities/check_librpa_options.py
```

If `librpa_f03.f90` changes, follow the documented stub generation from
`binding/fortran`:

```bash
../../utilities/convert_fortran_module_to_stub.py librpa_f03.f90 librpa_f03_stubs.f90
```

Review the generated diff and compile the affected binding when it changes.
The options checker does not prove ABI compatibility or numerical correctness.

## Numerical paths and controls

Choose the rows that can change the answer. Confirm effective switches in the
executed program. Use [OML case checks](oml-workflow.md) when an external
producer or template participates.

| Change | Follow and discriminate |
| --- | --- |
| Response | Follow `src/api/compute_rpa.cpp` and `src/core/{chi0,conventional_chi0}.cpp`. Resolve `chi0_method` independently of parallel routing. Frequency-only grids select conventional RPA under auto. Check full mesh, replicated states, spin, symmetry and shrink restrictions. Do not extend that route to GW or cRPA by analogy. Compare GL and an explicit conventional-on-minimax control using the available H2O cases or `test_conventional_chi0`. |
| Bare response output | Trace `src/api/export_chi0*.cpp` and `TFGrids::generate_static_export`. `output_chi0_rf` selects the smallest absolute frequency, while `output_chi0_static` rebuilds at zero with scaled minimax time nodes and weights. Check full auxiliary dimensions even with shrink, representative q rotations and unchanged main response. Inspect the ordinary RPA or uncoupled G0W0 build. QSGW, coupled builds and a Sigma restart do not establish export coverage. Use `rpa_aims_mole_H2O_chi0_export` and the applicable `verification/verify_chi0_symmetry_export.py` under `regression_tests`. |
| Symmetry and optics | Track the producer's Bloch convention, inverse phase, derivative, reciprocal shifts, antiunitary conjugation and occupation weights through `symmetry_context.cpp` and `dielecmodel.cpp`. Compare individual complex quantities against explicit full-BZ data with unequal star sizes. On the collinear reduced route, split an already star-weighted representative by the star size. Plain occupations take the active/full grid factor. Check SOC normalization and prior full-zone expansion separately. See [phase repair](https://github.com/AESM-Group/LibRPA/pull/117) and [weight derivation](https://github.com/AESM-Group/LibRPA/blob/d6c1f5dc1a3824e14878739c5c0dc49a8be1f01f/docs/theory/gw/analytical_head_wing.md). |
| Velocity | Check `driver/inputfile.cpp` by task. For G0W0 and standalone cRPA, `option_velocity = pyatb` or `native` replaces the old selector. Migrate preset 6 to 3 with native velocity. Native needs `replace_w_head`, 3, 4 or 53 and consistent H/S/r matrices and units. QSGW uses its own `qsgw_headwing_velocity` and permits 3 or 4 when replacing the head. For option 3 check `rotate_reference` or `current_hr`. Change inputs on a reused handler and compare to a fresh instance to catch a stale native frame in `Dataset::invalidate_compute_objects`. |
| Screening | Follow `compute_Wc_freq_q` in `src/core/epsilon.cpp`. Eligible scalar Gamma-only screening can be real. A Gamma point on a multi-k mesh, a spinor, full head/wing or symmetry restoration needs the complex route here. Trace SCF k groups, temporary q ownership and redistribution back to the caller's BLACS descriptor. Test uneven q counts, empty tiles, local element counts before narrowing, rectangular grids and coordinated failures as relevant. Start with `test_wc_qparallel` and `test_headwing_rewrite`. |
| QSGW and coupled cRPA | Follow `src/core/qsgw/task.cpp`, `checkpoint.cpp`, `crpa_qsgw_extension.cpp` and `crpa_workflow.cpp`. Distinguish the entering and updated state, density difference from the reference for Hartree, static potential and dynamic QP diagnostics. Check requested versus effective mixing (periodic inputs can force a direct update). Compare continuous and resumed trajectories. For cRPA fix parent and output orbitals, spin, transition selection, window, tracking and tensor averaging before comparing U or J. |
| Continuation | Trace `make_analycont` through GW resampling, QP roots and derivatives, QSGW matrices and `crpa_continuation.cpp`. Padé is the default here. AAA and ridge have distinct parameters and failure behavior. Check fitted nodes, held-out values, derivative, branch selection and failed states. Preserve the standalone cRPA source-node policy. |
| Matrix output and restart | Check the indexed binary EXX and correlation output in the [format change](https://github.com/AESM-Group/LibRPA/pull/65). Follow `G0W0::read_sigc` for binary versus legacy input. For binary, use rank zero's writer count and run ID. Check frequency, scalar kind, missing or mixed shards and obsolete higher-rank files. Compare reconstructed KS matrices, including a change of rank count where supported. See `test_sigc_matrix_output`. Distinguish this from a QSGW iteration checkpoint. |

For reproducibility, repeat the same binary and layout first. Then vary MPI
layout, OpenMP or BLAS threading separately. Compare matched intermediates
along the actual path (response, screened interaction, imaginary-axis
self-energy, projected matrix and roots). Distinguish summation-order effects
from an ill-conditioned continuation. Report timing and peak memory with
thread binding, device and workload. A kernel timing cannot predict total
GW cost.

## Input or numerical kernel

For producer input, inspect the appropriate section of `dataset_format.md` and
the producer's export implementation when needed. Pass units, basis order,
Bloch phase, and spherical-harmonic conventions as data. For example,
`driver/reader/reader_basis.cpp` translates presets before `h.set_basis_convention`.
Avoid host-name branches in kernels or inferring AO/KS basis from a filename.
Check the selected producer through an existing or small new numerical case.

For kernel or iteration changes, start at the API/driver call and identify the
live input, output storage, invalidated caches, and numerical invariant. QSGW
reuses the ordinary GW build each iteration, then projects into its fixed
reference basis. Preserving only eigenvalues can still leave stale wavefunction,
head/wing, exchange, or band caches. The precise rebuild policy comes from the
active branch, not from the method name alone.

For MPI/layout changes, trace global-to-local indices, empty rank contributions,
matrix descriptors, reductions, and collective order. A local exception before
a collective can strand other ranks. Select an existing MPI test for the
specific invariant and a relevant full calculation if output can change.

For performance changes, measure the same physical input and numerical settings
with matched ranks/threads; inspect the existing profiler before adding timers.
The developer guide recommends `output_level = critical` for profiling to reduce
output overhead. Retain numerical agreement alongside the timing comparison.

## Build and select validation

Check `thirdparty/manifest.cmake`, `docs/develop/thirdparty.md` and the
configure summary for managed archives, prepared sources, local patches,
external targets and unpinned overrides. Old `cmake.inc` settings and a
submodule update alone cannot configure this revision. Use the documented
CMake cache or `-D` settings and an appropriate offline cache when needed.
Record the LibRI/LibComm actually used by each executable.

Trace `resolve_linear_algebra_options` in `src/api/options.cpp` before claiming
backend coverage. Dense operations (`linear_algorithm`) and diagonalization
(`eigensolver_method`) resolve independently, with compile-time fallbacks and
GPU promotion. DDLA can run on CPU. Keep C++ connectors in `src/math`, raw
backend declarations in `src/interface` and option policy outside both.
Inspect the current workflows. CUDA/HIP build, install and consumer linking
in this revision do not exercise device numerics. For a CI claim match the
PR head and tested merge commit and report skipped jobs separately.

Inspect `CMakeCache.txt` for its source directory, compiler, MPI and dependency
paths. A copied build tree may still refer to the old checkout. Current options
include `LIBRPA_USE_LIBRI`, `LIBRPA_ENABLE_DRIVER`, `LIBRPA_ENABLE_TEST`,
`LIBRPA_ENABLE_CPP_TEST`, and `LIBRPA_ENABLE_FORTRAN_BIND`. Do not substitute the
obsolete `USE_LIBRI` spelling. Build targets include `rpa_lib` and `rpa_exe`;
the executable output name is set through `LIBRPA_DRIVER_NAME` (currently
`chi0_main.exe`). Configure with the project's applicable `examples/build`
recipe and actual dependencies, rather than assuming a universal toolchain.

Use `cmake --build` for the affected target and `ctest --test-dir ... -N` to
inspect registrations before selecting a component test with `-R`. Some CTest
entries already launch four MPI ranks; do not wrap the entire CTest invocation
in another MPI launcher. Fortran bindings/tests must be enabled to exercise them.

From `regression_tests`, inspect current CLI help and list the desired cases
before execution. This command selects a case without running it:

```bash
python3 run_regression.py list --use-libri -n 4 --nthreads 1 \
  --only qsgw_aims_mole_H2O_libri
```

For an actual run, use `full` with the chosen executable, the same applicable
build/runtime flags, selected cases, and a fresh `-d` workspace. Keep reports
with that run using `-o`; avoid `--force` over original outputs. Reuse
`testsuite.xml` comparators and inspect their current argument syntax before
copying a documentation example. Test selection, build success, numerical
agreement, and physical convergence are separate claims.
