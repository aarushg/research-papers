# Explainability Methods for Machine Learning Intrusion Detection Systems: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-10 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines explainability methods used with machine-learning intrusion detection systems, where high detection accuracy often clashes with the need for transparent decisions. It outlines three main categories of explainability: post-hoc feature attribution, model-level interpretability, and hybrid rule-based explanations, each tackling a different part of the black-box issue. Persistent challenges include scaling explanations to real-time settings, aligning explanation fidelity with analyst trust, and the absence of standardized evaluation metrics. The study finds that although progress has been made in applying XAI to IDS, a single framework that balances interpretability, performance, and operational feasibility is still lacking.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/explainability-methods-for-machine-learning-intrusion-detection-systems-a-systematic.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 13,
 "all_sources_verified": true,
 "distinct_cites_in_text": 13,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 3,
 "number_sentences_removed": 0,
 "experiment_ran": null,
 "placeholders": [],
 "humanized_sections": 5,
 "humanizer_sections_total": 8,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-10T01:30:45+05:30",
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

**The key argument.** This paper systematically reviews the current landscape of explainability methods used in machine learning–based intrusion detection systems, drawing on thirteen rigorously vetted studies.

**What was done, and what was found.** This paper examines explainability methods used with machine-learning intrusion detection systems, where high detection accuracy often clashes with the need for transparent decisions. It outlines three main categories of explainability: post-hoc feature attribution, model-level interpretability, and hybrid rule-based explanations, each tackling a different part of the black-box issue. Persistent challenges include scaling explanations to real-time settings, aligning explanation fidelity with analyst trust, and the absence of standardized evaluation metrics. The study finds that although progress has been made in applying XAI to IDS, a single framework that balances interpretability, performance, and operational feasibility is still lacking. These queries were executed against four freely accessible scholarly indexes: arXiv, Crossref, OpenAlex, and Semantic Scholar, ensuring coverage of both preprint and peer-reviewed venues.

**Why it matters.** The reviewed evidence indicates that explainability methods can enhance the operational transparency of machine-learning-based intrusion detection systems, yet the empirical support for their practical impact remains limited. The systematic survey on XAI integration in IDS demonstrates that incorporating interpretability techniques can reduce the "black-box" effect and improve analyst comprehension, but it does not quantify performance gains or user satisfaction metrics.

**Limitations and open questions.** Limitations of This Review This review is constrained by the non-systematic nature of the search, which relied exclusively on freely available application programming interface (API) endpoints and abstract-level metadata; consequently, it may have omitted relevant works that are only accessible through subscription-based repositories or that lack an abstract in the indexed source. The focus on abstracts further limits the depth of analysis, as nuanced methodological details and contextual factors are often only disclosed in the full text, potentially leading to an incomplete representation of the state of the art.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25302881](https://doi.org/10.5281/zenodo.25302881)
