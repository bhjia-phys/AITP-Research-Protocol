# Use the LibRPA materials database

Use the [catalog](https://aroundpeking.github.io/LibRPA-database/database/)
to locate a calculation, recover inputs, compare results or identify a basis.
[Read-only tools](https://github.com/AroundPeking/LibRPA-database/blob/56ddbfc44a148291e950e8bd7d50e7bfc59224aa/plugin/README.md)
and [contribution rules](https://github.com/AroundPeking/LibRPA-database/blob/56ddbfc44a148291e950e8bd7d50e7bfc59224aa/CONTRIBUTING.md)
were checked at `56ddbfc4`. Refresh the relevant record and rules when
currency matters. Distinguish a local clone, a Git ref and deployed data.

## Find comparable evidence

1. With the database MCP server use `database_overview` as needed, then
   `search_materials`. For an exact chemical system pass e.g.
   `elements=["Bi","Se"], element_mode="only", dimension="3d"`. Check formula,
   phase, cell, magnetic order, spin polarization, SOC, producer, functional,
   basis, mesh, sampling path, method and record type. Page with `offset`
   and `limit` until the reported total is covered for an exhaustive search.
2. Read `get_material(record_id)`, especially `summary`, `properties`,
   `software`, `species`, `archive_completeness` and `derived`. Compare
   `structure_identity` where available. Report the record ID and page,
   quantity, units, selection, evidence and limitations. `compare_gaps` with
   explicit `record_ids` is a starting table. Preserve each gap definition,
   electronic state and reference. Check `paper_values` and `properties`
   against the original files. A summary can prefer a value from the paper
   (e.g. a K-to-K gap) over a sampled band-path gap from the archive.
   Identify which one was returned. Keep sampled Gamma, restricted frontier,
   band-path and global gaps distinct. Check the sample and observable before
   using a measured gap. Keep missing values missing.
3. For example, [this Bi2Se3 calculation](https://aroundpeking.github.io/LibRPA-database/database/#/material/bi2se3-abacus-gw-dzp)
   records a non-SOC calculation. A formula match cannot supply a SOC benchmark.
   Test `spin_orbit` and the underlying input. For BSE, RPA energies, large
   systems or reader conversions, inspect the actual property and units.
   Archive completeness and per-property scientific validation are separate.

Without a registered server, the database checkout's standard-library
`plugin/mcp/server.py` speaks newline-delimited JSON-RPC. This offline example
uses the checkout's own catalog. Run at the database root. Omit the environment
override for the published catalog. No plugin installation is needed.

```bash
LIBRPA_DB_CATALOG_URL="$PWD/database/data.json" python3 plugin/mcp/server.py <<'JSON'
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"local-query","version":"1"}}}
{"jsonrpc":"2.0","method":"notifications/initialized"}
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"search_materials","arguments":{"elements":["Bi","Se"],"element_mode":"only","dimension":"3d"}}}
JSON
```

With HTTPS alone read [data.json](https://aroundpeking.github.io/LibRPA-database/database/data.json).
Join `calculations[].species[].set_id` to `basis_sets[].id`. Follow the record's
declared paths and URLs. For an individual record use
`data/calculations/<2d|3d>/<Material>/<id>/record.json` under the site root.
Use the [query guide](https://github.com/AroundPeking/LibRPA-database/blob/56ddbfc44a148291e950e8bd7d50e7bfc59224aa/plugin/skills/librpa-database-query/SKILL.md)
for HTTP examples. Recheck the actual server's supported record types.

## Retrieve only what the request needs

- Use `list_files(record_id, group)` and `read_file(record_id, path)`. Check
  truncation and the verified byte count before treating a preview as complete.
  For manual retrieval use the full record's `files` groups for `sha256`
  and `size_bytes`. The compact MCP listing can omit hashes. For referenced
  payloads use `external_url` and the declared `external_url_backup` on
  transport failure. Resolve local payloads relative to the site or matched
  checkout. Reject a size or digest mismatch and never replace an original.
  Check provenance and reuse permissions before redistribution.
- For supported band files use `get_band_table(record_id, method)`. Inspect
  `source_path` and spin. At the reviewed revision a GW request can select a
  QSGW file, and one spin file leaves other channels unchecked. Retrieve each
  needed file directly. Check k indices and coordinates, consistent alternating
  occupation/energy columns in eV, physical band offsets, energy zero, missing
  rows and failed states. Compare like observables without averaging records
  simply because the material labels match.

## Match the basis

Use `list_basis_sets(element)` then `get_basis_set(set_id)` for the actual
species bindings. Confirm PP, physical NAO and auxiliary provenance with
original inputs, aliases and hashes. `basis_candidates`, a matching basename
or a `for_aux` orbital cannot prove the production NAO. Keep FHI-aims
species defaults tied to the actual `control.in`. Follow the
[domain basis guidance](../../README.md#methods) for ABACUS assets.

Check `auxiliary_basis.mode` and production evidence. A
`prebuilt_abfs_pca` replay needs the original declared ABF and preorthogonalization.
For `pca_generated` or `otf_2c_lri_generated` check the generation inputs
and threshold. For OTF verify `exx_abfs_mode otf_2c_lri`, the effective
`exx_otf_eps_cut` and Bessel controls. Do not add `ABFS_ORBITAL` for OTF.
Keep generation separate from the choice to shrink the response basis.

A concrete mismatch illustrates why defaults matter. The
[ABACUS field initializer](https://github.com/AroundPeking/abacus-develop/blob/149d21befc55ff886342afc07912bd643865c24f/source/source_io/module_parameter/input_parameter.h#L626-L631)
sets the cutoff to `1e-5`. The [archive check](https://github.com/AroundPeking/LibRPA-database/blob/56ddbfc44a148291e950e8bd7d50e7bfc59224aa/scripts/library.py#L1304-L1323)
assumes `1e-6` when the keyword is absent. Pin the agreed value in a new input.
For a historical run recover the executed setting and flag any discrepancy.
Preserve raw evidence and report any unresolved discrepancy.

## Prepare a contribution

Start only for a requested archive task. Use `contribution_guide`, the target's
[database intake instructions](https://github.com/AroundPeking/LibRPA-database/blob/56ddbfc44a148291e950e8bd7d50e7bfc59224aa/plugin/skills/librpa-database-intake/SKILL.md)
and its current validation workflow. For a suitability question stop at the
candidate summary. State the source run, property definition, software identity,
basis, missing evidence, redistribution rights and limitations.

For a requested contributor draft use the matching record type and a new
case ID. Stage sanitized copies of same-run inputs, results, logs and figures
with evidence paths, byte sizes and hashes. Preserve original scientific
values including nonfinite diagnostics. Exclude secrets, private paths,
host identifiers and restricted payloads. Establish software identity with
full source commits or executable SHA-256 as required by the current validator.
Never claim a historical exception for a new record.

Regenerate the catalog, indices and applicable evidence views using the
repository scripts. Check completeness, catalog, indexes, public scan,
Python and Node tests against the target workflow. Distinguish byte-download
failures from scientific failures. Upload provenance checks require Git history
including the adding commit. Report pending checks honestly. The MCP tools
are read-only. Publish through a reviewed data PR only when authorized.
Do not upload directly to the external archive. After an authorized merge
check the deployment revision, record and archived byte hashes.
