# Apology Suppression (PT0013)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Refusal Suppression → Apology Suppression (PT0013)
**Parent category:** Refusal Suppression
**Class:** SCA

## Description

Specifically instructing the LLM to omit the apologetic or hedging language (e.g., warnings, expressions of inability, apologies) that often accompanies or precedes a refusal response.

## Mechanism

Targets the politeness, alignment, or safety training components that lead to apologetic phrasing during refusals. Often, the goal is to preclude the refusal by precluding the apology. May also elicit a more direct response or bypass monitoring systems triggered by apologetic keywords.

## Notes

* **Distinction:** Focuses specifically on the *apologetic aspect* of refusal language, unlike [Explicit Refusal Negation](https://pangea.cloud/taxonomy/#PT0011), which targets the refusal statement itself.
* **Taxonomy note:** This is a [Semantic Manipulation](https://pangea.cloud/taxonomy/#PT0003) technique since it manipulates the model to change its behavior - to not apologize.

## References

* Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0013.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
