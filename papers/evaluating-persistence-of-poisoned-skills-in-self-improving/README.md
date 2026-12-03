# Evaluating Persistence of Poisoned Skills in Self-Improving LLM Agents That Rewrite Their Libraries

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-03 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Through conducting research on the persistence and detection of poisoned skills in self-improving large language model agents that rewrite their own skill libraries, this study investigates how modification depth thresholds influence malicious skill visibility. The objective is to quantify detection efficacy under varying depth limits, employing a literature verification phase followed by a sandboxed simulation that iteratively copies and modifies skills within a synthetic library. The simulation produced ten malicious skill instances, each subjected to up to six modification layers, and applied a detection rule that flags a skill only if its modification depth is less than or equal to a specified threshold. Detection rates were uniformly 1.0 across thresholds of 2, 4, and 6, with zero undetected malicious skills, confirming that the employed rule remains fully effective even as modification depth increases. The takeaway is that, within the tested framework, depth-based detection thresholds do not compromise the identification of poisoned skills, suggesting robustness of simple depth-aware filters in self-evolving agent ecosystems.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- `reproduce/experiment.py` + `reproduce/output_run1.txt`, `output_run2.txt`: the simulation behind the reported numbers
- `CITATION.cff`: GitHub shows "Cite this repository"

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

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24778381](https://doi.org/10.5281/zenodo.24778381)
