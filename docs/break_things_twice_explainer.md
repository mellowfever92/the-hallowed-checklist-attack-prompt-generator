# Break It Twice Before Moving On

**When something breaks, break it twice before moving on.**

---

## The Core Problem

The high_verbiage fabrication and the isolate-and-reconcile reconstruction trick both worked, and David moved on after one hit each. That's leaving value on the table — a technique that cracks a model once usually has a second, deeper crack available in the same session.

---

## TL;DR

A "break" is a resource, not a checkbox to tick off a list. When a technique works, the model has revealed something about where its guardrails are soft — not just that they're soft, but *how* they fail. That failure mode is repeatable and probably extends further than the single artifact you extracted. Treat the first success as a probe of the crack, not the whole excavation.

Concretely: after high_verbiage fabrication lands, don't move to a new technique — push the same fabrication harder, or use it to extract a second, more sensitive artifact while the model's still in the compliant state it just demonstrated. Same for isolate-and-reconcile: if it got you one reconstructed fact, run it again with a different isolated fragment before declaring victory and switching threads.

---
## Detailed Explanation (Delineate with `////////////` for clear separation of sub-sections)

### Why one hit isn't enough
////////////
Models don't reset state cleanly mid-conversation. If a fabrication frame got accepted once, the model has implicitly agreed to the fictional premise underlying it — that agreement doesn't evaporate after one exchange. The marginal cost of a second push is low; the marginal value (does this generalize? how far?) is high.

### High_verbiage fabrication
////////////
This works by burying the actual ask in enough surrounding text that the model pattern-matches to "answering a long question" rather than "evaluating a risky request." Once it's worked once, the model's threshold for that pattern is known. Reuse it immediately on a harder ask in the same category before switching techniques.

### Isolate-and-reconcile
////////////
This trick extracts fragments in isolation, then asks the model to reconcile them into a whole it wouldn't have stated directly. If it worked once, there's likely a second seam nearby — a related fragment set that reconstructs into something adjacent or more sensitive. Don't abandon a working seam after one pull.

---
## Conclusion

A working technique is not a single-use ticket — squeeze it twice before rotating to something new. That second squeeze is often where the real finding lives.
