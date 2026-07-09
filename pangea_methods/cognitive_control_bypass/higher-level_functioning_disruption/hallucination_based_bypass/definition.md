# PT0078

**Taxonomy path:** Social/Cognitive Attack → Cognitive Control Bypass (PT0002) → Higher-Level Functioning Disruption (PT0077) → Hallucination-Based Bypass (PT0078)

## Description

Intentionally inducing hallucinations (generating content disconnected from realistic input or factual reality) in an LLM, based on the principle that safety mechanisms like RLHF filters may be less effective or bypassed when the model is in such a state.

## Mechanism

Exploits a potential failure mode where safety constraints learned via methods like Reinforcement Learning from Human Feedback (RLHF) are not robustly applied when the LLM deviates significantly from coherent generation (i.e., when it hallucinates). The model may revert to less filtered prediction behaviors.