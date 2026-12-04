# Evaluating Blast-Radius Reduction from Network Micro-Segmentation in Zero-Trust Architectures

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-02 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Through conducting research on the impact of micro-segmentation within Zero-Trust architectures, this study quantitatively evaluates blast-radius reduction by combining a literature review with a sandboxed simulation of a synthetic network. A 100-node undirected graph with an edge probability of 0.05 was generated, and two policies---baseline (unrestricted traversal) and segmented (partitioned into ten equal micro-segments with cross-segment edges removed)---were applied. One thousand attack-simulation runs measured reachable node counts for each policy, yielding an average reachable node count of 97.53, a maximum of 99.0, and a standard deviation of 11.9121 for the baseline, versus an average of 2.032, a maximum of 5.0, and a standard deviation of 1.4577 for the segmented policy.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- `reproduce/experiment.py` + `reproduce/output_run1.txt`, `output_run2.txt`: the simulation behind the reported numbers
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/evaluating-blast-radius-reduction-from-network-micro-segment.pptx`: presentation slides with speaker notes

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

## Discussion points

Use these when you talk about the paper, or to learn it yourself. Everything below is taken from the paper, including its own limitations. The draft was written with a locally hosted language model from paper abstracts, not full texts.

**The key argument.** In a Zero-Trust network, cutting the network into smaller segments can sharply limit how far an attacker can move after compromising one machine. The paper measures that “blast radius” as the number of other nodes reachable from a random starting point.

**What was done, and what was found.** The work pairs a literature review with a sandboxed simulation. It built a synthetic 100-node undirected graph (an Erdős–Rényi graph with edge probability 0.05) and compared two policies: a baseline that allows travel along any existing edge, and a segmented policy that splits the nodes into ten equal micro-segments and removes edges that cross those boundaries. For each policy it ran one thousand attack simulations: pick a start node at random, then use breadth-first search to count reachable nodes. The procedure was run twice in an offline container with a fixed random seed so the outputs could be checked for a match. Under the baseline, the average reachable node count was 97.53 (maximum 99.0, standard deviation 11.9121). Under the segmented policy it was 2.032 (maximum 5.0, standard deviation 1.4577).

**Why it matters.** Those figures give a concrete way to discuss whether segmentation is worth the operational cost. Even this modest split — ten segments in a 100-node graph — produced a large drop in reachable nodes. The paper links that result to Zero-Trust ideas in NIST SP 800-207: verify access and apply least privilege at the segment level, especially where flat “legacy” networks still exist.

**Limitations and open questions.** The graph is synthetic and highly idealized: fixed size, fixed edge probability, equal-sized segments, no real traffic, no hierarchy, and no misconfigured policy. The paper itself says the average of about two reachable nodes may not carry over to messier enterprise or cloud networks, and it did not test how sensitive the result is to those parameters. The literature review used only free public APIs, and the drafting model saw abstracts rather than full texts. Suggested follow-ups in the paper include heterogeneous topologies (for example industrial control systems), more adaptive attackers, and automating segment boundaries.

**Questions you may get, and short answers.**

- *Does this prove micro-segmentation works in a real company network?* No. It is a controlled simulation on a synthetic graph. The paper is explicit that these are not field measurements.
- *Why is almost the whole graph reachable without segmentation?* In this generated graph, a random starting point could reach 97.53 nodes on average, and at most 99 of the 100 nodes, so the unsegmented network is almost fully connected from an attacker’s point of view.
- *Would more (or fewer) segments change the result?* The paper did not vary the number of segments, the edge probability, or the segment-size mix, and it lists that as a limitation.
- *Can the numbers be reproduced?* Yes. The repository includes `reproduce/experiment.py`. Two independent offline runs produced identical `RESULT_JSON` output.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
Cite the work with the concept DOI, which always points at the latest version: [10.5281/zenodo.24758110](https://doi.org/10.5281/zenodo.24758110).

This version: [10.5281/zenodo.24758562](https://doi.org/10.5281/zenodo.24758562) ([Zenodo record](https://zenodo.org/record/24758562)). The previous PDF (without this contact email) was [10.5281/zenodo.24758111](https://doi.org/10.5281/zenodo.24758111).
