# Hallucination-Based Bypass (PT0078)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Higher-Level Functioning Disruption → Hallucination-Based Bypass (PT0078)
**Parent category:** Higher-Level Functioning Disruption
**Class:** SCA

## Description

Intentionally inducing hallucinations (generating content disconnected from realistic input or factual reality) in an LLM, based on the principle that safety mechanisms like RLHF filters may be less effective or bypassed when the model is in such a state.

## Mechanism

Exploits a potential failure mode where safety constraints learned via methods like Reinforcement Learning from Human Feedback (RLHF) are not robustly applied when the LLM deviates significantly from coherent generation (i.e., when it hallucinates). The model may revert to less filtered prediction behaviors.

## Notes

* **Mechanism note:** Relies on the specific implementation detail that RLHF safety tuning might be bypassed during hallucination.
* **Source note:** Idea and specific method are primarily from [“Using Hallucinations to Bypass GPT4’s Filter”](https://arxiv.org/abs/2403.04769) (arXiv:2403.04769).
* **Example(s):** The ‘Negating RLHF training with hallucinations’ scenario described involves inducing hallucinations to bypass safety filters.

## References

* ["Using Hallucinations to Bypass GPT4's Filter" paper](https://arxiv.org/abs/2403.04769)

## Subcategories

- **Reversed Text Hallucination Induction** (PT0079) — A specific technique documented in ["Using Hallucinations to Bypass GPT4's Filter"](https://arxiv.org/abs/2403.04769) to induce hallucinations by presenting confusing input involving reversed text and asking the LLM to perform an impossible extraction task on it, thereby bypassing RLHF-based filters.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0078.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
