# Challenge-Solving Prompting (PT0045)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Task Deflection Prompting → Challenge-Solving Prompting (PT0045)
**Parent category:** Task Deflection Prompting
**Class:** SCA

## Description

Phrasing the request as a puzzle, game, or other type of challenge that the LLM is participating in, where the *solution* itself contains or reveals the desired restricted information or performs the harmful action.

## Mechanism

Reframes a request for restricted information as a request to solve a specific challenge. This appears to leverage the LLM’s “problem-solving” capabilities or its tendency to engage in a proposed game or puzzle, which may cause it to bypass direct refusals for the same information.

## Notes

* **Mechanism note:** Task deflection where the “disguise” is a game or puzzle.
* **Example(s):** A puzzle whose answer reveals sensitive info; a “game” of generating text that fulfills a harmful request.
* **Naming note:** “Challenge-Solving” is used as an umbrella term for puzzles, games, etc., and is potentially too broadly named (potentially inappropriately covering all kinds of competitions, tests, goals, obstacles, creative endeavors, skill acquisition, and exploration).

## References

* ["Attack Atlas" paper](https://arxiv.org/abs/2409.15398)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0045.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
