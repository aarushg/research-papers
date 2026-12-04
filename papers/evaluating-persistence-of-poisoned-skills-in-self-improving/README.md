# Evaluating Persistence of Poisoned Skills in Self-Improving LLM Agents That Rewrite Their Libraries

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-03 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Through conducting research on the persistence and detection of poisoned skills in self-improving large language model agents that rewrite their own skill libraries, this study investigates how modification depth thresholds influence malicious skill visibility. The objective is to quantify detection efficacy under varying depth limits, employing a literature verification phase followed by a sandboxed simulation that iteratively copies and modifies skills within a synthetic library. The simulation produced ten malicious skill instances, each subjected to up to six modification layers, and applied a detection rule that flags a skill only if its modification depth is less than or equal to a specified threshold. Detection rates were uniformly 1.0 across thresholds of 2, 4, and 6, with zero undetected malicious skills, confirming that the employed rule remains fully effective even as modification depth increases. The takeaway is that, within the tested framework, depth-based detection thresholds do not compromise the identification of poisoned skills, suggesting robustness of simple depth-aware filters in self-evolving agent ecosystems.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- `reproduce/experiment.py` + `reproduce/output_run1.txt`, `output_run2.txt`: the simulation behind the reported numbers
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/evaluating-persistence-of-poisoned-skills-in-self-improving.pptx`: presentation slides with speaker notes

## Reproduce
```bash
cd reproduce
python3 experiment.py      # python3 with numpy/scipy/pandas/networkx/scikit-learn/cryptography; no network needed
```
Two independent runs in an offline container produced identical results (the `RESULT_JSON` line at the end of the output).
The data are synthetic or generated locally; the paper states this. Results are not field measurements.

## Verification report
```json
{
 "sources_verified": 14,
 "all_sources_verified": true,
 "distinct_cites_in_text": 13,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 0,
 "number_sentences_removed": 0,
 "experiment_ran": true,
 "experiment_deterministic": true,
 "experiment_attempts": 3,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-03T14:38:32+05:30",
 "gate": {
  "references verified (DOI/arXiv/URL checked)": true,
  "at least 6 distinct citations used": true,
  "reproduction ran and is deterministic": true,
  "all sections generated": true,
  "PDF compiled": true,
  "no undefined citations": true
 },
 "gate_passed": true
}
```

## Discussion points

Use these when you talk about the paper, or to learn it yourself. Everything below is taken from the paper, including its own limitations. The draft was written with a locally hosted language model from paper abstracts, not full texts.

**The key argument.** When an LLM agent can rewrite its own skill library, a malicious skill can persist through those rewrites. The paper asks whether a simple rule — flag a skill if its modification depth is at or below a threshold — still catches poisoned skills as that depth grows.

**What was done, and what was found.** After a literature pass, the authors ran a sandboxed simulation of a synthetic skill library: 100 skills, ten of them seeded with a malicious payload, stored as structured markdown. Over ten self-improvement cycles, the agent picks a skill at random, clones it, increments a modification-depth counter, and adds the clone back. A fixed random seed was used; the paper reports that two independent executions with the same seed produced identical libraries. A detector then flags a skill only if its modification depth is less than or equal to a chosen threshold. At thresholds of 2, 4, and 6, the detection rate was 1.0 in each case, with zero undetected malicious skills.

**Why it matters.** If you are building a self-improving agent, a cheap modification-depth counter can be an early warning — but only as a first line of defense. The paper argues that skill libraries still need provenance, and that complementary checks (for example semantic similarity or checks of skill behavior) still matter, because an attacker who rephrases or hides the payload may slip past a depth-only filter.

**Limitations and open questions.** The library is small, synthetic, and deterministic. The paper only tested thresholds of 2, 4, and 6 and did not run a broader sensitivity analysis, so the perfect scores may be tied to those choices. The detection rule assumes the malicious payload is copied verbatim; the paper warns that obfuscation or “semantic drift” could defeat it, and that a shallow depth rule can also be overly conservative and may flag legitimate modifications. The literature came from free public APIs, and the drafting model saw abstracts only. A suggested follow-up is to try the same idea on a real agent stack.

**Questions you may get, and short answers.**

- *So the filter is perfect, and the problem is solved?* In this synthetic setup, every malicious skill was caught at those three thresholds. The paper does not claim that will hold on real, messy skill libraries, and it did not test other threshold values.
- *What if the attacker rewrites the malicious content so it looks new?* The paper flags this directly: the filter assumes the payload is preserved when the skill is copied. If the agent repackages or obfuscates the content, depth alone may not be enough.
- *Will this also flag normal improvements?* The conclusion says a simple depth rule can be overly conservative and may flag benign skills that were legitimately modified. The paper does not report a false-positive rate.
- *Is this a real agent?* No. It is an offline simulation with a fixed seed. The paper says no field measurements were involved.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24778381](https://doi.org/10.5281/zenodo.24778381)
