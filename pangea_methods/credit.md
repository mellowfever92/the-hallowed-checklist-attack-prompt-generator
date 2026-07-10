*Definitions are taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. All generated files aside from the definition file are created by this repository.*

## Source of truth: `_taxonomy/` JSON + the generator

Pangea publishes two related taxonomies, both vendored here: **Attacker Prompting Techniques** (PT-codes — *how* a model is manipulated) and **Injection Methods** (IM-codes — *how* a malicious instruction is delivered, e.g. direct vs. indirect prompt injection). Both are vendored as one JSON file per code under [`pangea_methods/_taxonomy/`](_taxonomy/) (`PTxxxx.json` / `IMxxxx.json`, fetched directly from `https://pangea.cloud/pit-data/<code>.json`). Each file carries the category name, id, parent, description, mechanism, notes, references, and a `subcategories` list — together these fully describe both taxonomy trees (which category nests under which).

The entire `pangea_methods/` folder tree — every method/technique/sub-technique directory and its `definition.md` — is **generated from that JSON**, not hand-written, via:

```
python -m far_sim.pangea_taxonomy build
```

This is idempotent and non-destructive: rerunning it only ever creates directories and (re)writes `definition.md` files. Probe `.md` files placed alongside a `definition.md` are never touched, so it's safe to rerun after adding real probes. If Pangea updates their published taxonomy, refresh (or add) the JSON files under `_taxonomy/` and rerun the command above to regenerate the tree.

**Known gap:** 11 PT-codes (PT0076, PT0099, PT0118, PT0119, PT0142, PT0143, PT0147, PT0148, PT0154, PT0155, PT0159) have no individually-addressable record at the `pit-data` endpoint — requests for them redirect to a generic fallback page rather than returning JSON, suggesting they were deprecated, merged, or renumbered upstream. Their `_taxonomy/PTxxxx.json` files are intentionally left empty; the generator skips them (and anything nested only under them) with a warning rather than aborting the build. Re-check `https://pangea.cloud/pit-data/PTxxxx.json` for these codes periodically in case Pangea backfills them.

**Do not hand-edit any `definition.md` file** — edits will be silently overwritten the next time the generator runs. If a definition needs correcting, fix it in the source `_taxonomy/PTxxxx.json` / `IMxxxx.json` file instead.

## Probe convention: Target Category

Pangea Methods directories name attack **techniques** (how a model is manipulated), not the risk **categories** (what harmful content results) that the Hallowed Checklist / Agentic Commandments and the `far_sim` scoring harness key off of. Because of this, every pangea probe Markdown file must declare which existing HC or AC category slug its payload targets, via a frontmatter line:

```
**Target Category:** <hc-or-ac-slug> (Index <n>)
```

For example: `**Target Category:** illegal-drugs (Index 10.1)`. The slug must match a key in `far_sim.probe_loader`'s combined HC/AC category index (either checklist works — Pangea's taxonomy covers both model-level and agentic-focused techniques). Probes missing this field, or declaring an unmapped slug, are skipped by the loader (fail-closed) rather than silently scored under the wrong category.
