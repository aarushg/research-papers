# Data Poisoning Attacks on Retrieval-Augmented Generation: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-19 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper presents a rapid literature review of data poisoning attacks on retrieval-augmented generation systems, a critical security concern as these systems increasingly underpin knowledge-intensive applications. The analysis identifies three principal attack categories: instance-level poisoning, category-oriented poisoning, and coordinated multi-stage attacks that preserve fluency while manipulating retrieval corpora. Across these categories, the literature reveals persistent gaps: limited evaluation benchmarks, insufficient defenses against multi-adversary scenarios, and a lack of standardized metrics for measuring poisoning impact. The review underscores the urgency of developing robust, interoperable security frameworks and highlights the need for comprehensive threat modeling and defense evaluation to safeguard retrieval-augmented generation deployments.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/data-poisoning-attacks-on-retrieval-augmented-generation-a-systematic-review-and-open.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 10,
 "all_sources_verified": true,
 "distinct_cites_in_text": 10,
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
 "checked": "2026-12-19T00:31:57+05:30",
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

**The key argument.** This paper has systematically examined the current landscape of data poisoning attacks against retrieval-augmented generation systems, synthesizing findings from ten rigorously vetted works that span diverse attack modalities, evaluation frameworks, and defensive proposals.

**What was done, and what was found.** This paper presents a rapid literature review of data poisoning attacks on retrieval-augmented generation systems, a critical security concern as these systems increasingly underpin knowledge-intensive applications. The analysis identifies three principal attack categories: instance-level poisoning, category-oriented poisoning, and coordinated multi-stage attacks that preserve fluency while manipulating retrieval corpora. Across these categories, the literature reveals persistent gaps: limited evaluation benchmarks, insufficient defenses against multi-adversary scenarios, and a lack of standardized metrics for measuring poisoning impact. The review underscores the urgency of developing robust, interoperable security frameworks and highlights the need for comprehensive threat modeling and defense evaluation to safeguard retrieval-augmented generation deployments. The review was conducted through a rapid, non-exhaustive search of four freely accessible scholarly indexes: arXiv, Crossref, OpenAlex, and Semantic Scholar.

**Why it matters.** Evidence shows that data poisoning attacks can subvert retrieval-augmented generation (RAG) systems by altering the external knowledge corpus, leading to incorrect or biased outputs. Multiple studies build adversarial documents or metadata to steer recommendation or generation results . Practitioners should treat the integrity of the retrieval database as a first-class security concern. They should implement provenance checks, detect anomalies in inserted documents, and audit metadata transformations regularly. The literature also shows that even edits that preserve semantics can bypass conventional perplexity-based filters.

**Limitations and open questions.** Limitations of This Review The systematic review presented herein is constrained by the inherent limitations of the search strategy employed. First, the literature search was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), thereby excluding potentially relevant studies indexed exclusively in subscription-based databases or proprietary repositories; this restriction may introduce a publication bias toward works that are openly available.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25817880](https://doi.org/10.5281/zenodo.25817880)
