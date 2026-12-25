# Machine Unlearning and the Right to Erasure: A Systematic Review of Techniques and Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-05 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper investigates the intersection of machine unlearning and the right to erasure mandated by privacy regulations, focusing on how trained models can be instructed to forget specific data contributions while preserving utility. The review identifies three methodological families: (i) retraining-based approaches that re-train on subsets of data, (ii) post-hoc forgetting techniques that adjust model parameters or outputs, and (iii) verification frameworks that assess compliance with deletion requests. Across these families, challenges include the impossibility of perfect retrain equivalence in multi-stage pipelines, the trade-off between forgetting efficacy and model performance, and the vulnerability of unlearning to privacy and security attacks. The paper concludes that while significant progress has been made, a unified, provably secure, and computationally efficient unlearning paradigm remains an urgent research priority.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/machine-unlearning-and-the-right-to-erasure-a-systematic-review-of-techniques-and.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 18,
 "all_sources_verified": true,
 "distinct_cites_in_text": 12,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 2,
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
 "checked": "2026-12-05T04:54:27+05:30",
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

**The key argument.** This paper examined the current landscape of machine unlearning techniques and their alignment with the right to erasure required by contemporary data protection regulations, using only peer-reviewed and preprint literature found in the search.

**What was done, and what was found.** This paper investigates the intersection of machine unlearning and the right to erasure mandated by privacy regulations, focusing on how trained models can be instructed to forget specific data contributions while preserving utility. The review identifies three methodological families: (i) retraining-based approaches that re-train on subsets of data, (ii) post-hoc forgetting techniques that adjust model parameters or outputs, and (iii) verification frameworks that assess compliance with deletion requests. Across these families, challenges include the impossibility of perfect retrain equivalence in multi-stage pipelines, the trade-off between forgetting efficacy and model performance, and the vulnerability of unlearning to privacy and security attacks. The paper concludes that while significant progress has been made, a unified, provably secure, and computationally efficient unlearning paradigm remains an urgent research priority. Each candidate record retrieved from these sources was verified by its Digital Object Identifier, arXiv identifier, or persistent URL before it could be considered for inclusion, ensuring that only formally published or pre-published works were retained.

**Why it matters.** Machine unlearning methods—including Sharded, Isolated, Sliced and Aggregated (SISA) training, zero-shot unlearning, and SAFEMax for diffusion models—reduce computational cost compared to full retraining and keep model performance within acceptable limits. This has been shown in antimicrobial resistance prediction and text-to-image generation studies . No method guarantees Retrain Equivalence, the state where a model behaves exactly like one trained from scratch on the remaining data, especially in multi-stage pipelines with changing data distributions and objectives . Therefore, practitioners should view current unlearning algorithms as approximate replacements for retraining.

**Limitations and open questions.** The systematic review presented herein is constrained by several methodological limitations that warrant explicit acknowledgment. First, the literature search was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), thereby excluding proprietary databases and conference proceedings that require subscription access; this restriction may have omitted relevant studies that are not indexed in the chosen platforms.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25636014](https://doi.org/10.5281/zenodo.25636014)
