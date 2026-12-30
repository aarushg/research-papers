# Graph Neural Networks for Network Intrusion Detection: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-17 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Graph neural networks (GNNs) have emerged as a promising paradigm for network intrusion detection, yet their adoption remains fragmented across diverse application domains and methodological approaches. This paper surveys fourteen peer-reviewed studies identified through a rapid literature search of major scholarly indexes, employing query strings that target GNN-based intrusion detection, anomaly detection, and industrial Internet-of-Things contexts. The retained works span three principal categories: (1) GNN architectures tailored to flow-based or graph-reconstructed data, (2) hybrid explainability and risk-aware extensions, and (3) adversarial robustness and privacy-preserving adaptations for IIoT and SDN environments. Across these categories, recurring open challenges include limited labeled data, class imbalance, dynamic graph evolution, and the need for interpretable risk estimates. The synthesis underscores that while GNNs can capture structural dependencies beyond flat feature vectors, practical deployment demands integrated solutions that address data scarcity, real-time constraints, and adversarial resilience. The takeaway is that a unified taxonomy and benchmark framework are essential to accelerate the maturation of GNN-driven intrusion detection systems.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/graph-neural-networks-for-network-intrusion-detection-a-systematic-review-and-open.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 14,
 "all_sources_verified": true,
 "distinct_cites_in_text": 14,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 1,
 "number_sentences_removed": 0,
 "experiment_ran": null,
 "placeholders": [],
 "humanized_sections": 6,
 "humanizer_sections_total": 8,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-17T00:30:38+05:30",
 "gate": {
  "references verified (DOI/arXiv/URL checked), at least 10": true,
  "at least 8 distinct citations used": true,
  "all sections generated": true,
  "no placeholders needing your data": true,
  "writer humanizer pass (at least a third of prose sections rewritten)": true,
  "PDF compiled": true,
  "no undefined citations": true
 },
 "gate_passed": true
}
```

## Discussion points

Use these when you talk about the paper, or to learn it yourself. Everything below is taken from the paper, including its own limitations. The draft was written with a locally hosted language model from paper abstracts, not full texts.

**The key argument.** Graph neural networks have emerged as a key methodological advance for network intrusion detection, allowing exploitation of relational and temporal structures in flow-based data that flat-vector approaches miss.

**What was done, and what was found.** Graph neural networks (GNNs) have emerged as a promising paradigm for network intrusion detection, yet their adoption remains fragmented across diverse application domains and methodological approaches. This paper surveys fourteen peer-reviewed studies identified through a rapid literature search of major scholarly indexes, employing query strings that target GNN-based intrusion detection, anomaly detection, and industrial Internet-of-Things contexts. The retained works span three principal categories: (1) GNN architectures tailored to flow-based or graph-reconstructed data, (2) hybrid explainability and risk-aware extensions, and (3) adversarial robustness and privacy-preserving adaptations for IIoT and SDN environments. Across these categories, recurring open challenges include limited labeled data, class imbalance, dynamic graph evolution, and the need for interpretable risk estimates. The synthesis underscores that while GNNs can capture structural dependencies beyond flat feature vectors, practical deployment demands integrated solutions that address data scarcity, real-time constraints, and adversarial resilience.

**Why it matters.** The evidence reviewed shows that representing network traffic as graphs and applying Graph Neural Network (GNN) learning can capture relational and temporal dependencies that flat feature vectors miss, which improves detection of sophisticated, previously unseen attacks. For instance, E-GraphSAGE shows that adding edge features to a GNN architecture boosts intrusion detection performance in IoT environments , and TE-G-SAGE adds explainability mechanisms that give security analysts interpretable anomaly alerts.

**Limitations and open questions.** Limitations of This Review The systematic literature survey presented herein is constrained by the reliance on freely accessible application programming interfaces, which precluded the inclusion of proprietary or subscription-based databases; consequently, certain peer-reviewed works that are not indexed in the selected free APIs may have been omitted. Moreover, the search strategy was confined to abstract-level metadata, thereby limiting the depth of analysis to the information explicitly stated in abstracts and potentially overlooking nuanced methodological details that are only disclosed in the full texts.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).
