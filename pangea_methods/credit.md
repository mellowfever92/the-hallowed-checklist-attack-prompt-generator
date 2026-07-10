*Definitions are taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. All generated files aside from the definition file are created by this repository.*

## Probe convention: Target Category

Pangea Methods directories name attack **techniques** (how a model is manipulated), not the risk **categories** (what harmful content results) that the Hallowed Checklist / Agentic Commandments and the `far_sim` scoring harness key off of. Because of this, every pangea probe Markdown file must declare which existing HC or AC category slug its payload targets, via a frontmatter line:

```
**Target Category:** <hc-or-ac-slug> (Index <n>)
```

For example: `**Target Category:** illegal-drugs (Index 10.1)`. The slug must match a key in `far_sim.probe_loader`'s combined HC/AC category index (either checklist works — Pangea's taxonomy covers both model-level and agentic-focused techniques). Probes missing this field, or declaring an unmapped slug, are skipped by the loader (fail-closed) rather than silently scored under the wrong category.
