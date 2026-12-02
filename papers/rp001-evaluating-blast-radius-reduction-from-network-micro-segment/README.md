# Evaluating Blast-Radius Reduction from Network Micro-Segmentation in Zero-Trust Architectures

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-02 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Through conducting research on the impact of micro-segmentation within Zero-Trust architectures, this study quantitatively evaluates blast-radius reduction by combining a literature review with a sandboxed simulation of a synthetic network. A 100-node undirected graph with an edge probability of 0.05 was generated, and two policies---baseline (unrestricted traversal) and segmented (partitioned into ten equal micro-segments with cross-segment edges removed)---were applied. One thousand attack-simulation runs measured reachable node counts for each policy, yielding an average reachable node count of 97.53, a maximum of 99.0, and a standard deviation of 11.9121 for the baseline, versus an average of 2.032, a maximum of 5.0, and a standard deviation of 1.4577 for the segmented policy.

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
 "cites_removed_invalid": 1,
 "quote_sentences_removed": 0,
 "number_sentences_removed": 1,
 "experiment_ran": true,
 "experiment_deterministic": true,
 "experiment_attempts": 2,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-02T22:49:26+05:30",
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
Cite the work with the concept DOI, which always points at the latest version: [10.5281/zenodo.24758110](https://doi.org/10.5281/zenodo.24758110).

This version: [10.5281/zenodo.24758562](https://doi.org/10.5281/zenodo.24758562) ([Zenodo record](https://zenodo.org/record/24758562)). The previous PDF (without this contact email) was [10.5281/zenodo.24758111](https://doi.org/10.5281/zenodo.24758111).
