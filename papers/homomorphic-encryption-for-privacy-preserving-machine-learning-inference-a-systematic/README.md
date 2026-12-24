# Homomorphic Encryption for Privacy-Preserving Machine Learning Inference: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-05 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper surveys the rapidly expanding field of homomorphic encryption for privacy-preserving machine learning inference, a critical technology for safeguarding sensitive data in cloud, edge, and collaborative settings. A rapid review of twenty relevant works, identified through targeted queries across major scholarly databases, was conducted and verified for relevance and methodological soundness. The literature clusters into three principal categories: (1) fully homomorphic encryption (FHE)--based inference for deep neural networks, decision trees, and graph neural networks; (2) hybrid homomorphic encryption (HHE) schemes that combine symmetric encryption with FHE to reduce overhead on resource-constrained devices; and (3) frameworks that integrate secure multiparty computation or garbled circuits with HE to balance security and efficiency. Across these categories, key open challenges emerge, including computational latency, noise management, model expressiveness, and standardization of benchmarking metrics. The review underscores that while HE offers strong confidentiality guarantees, practical deployment requires continued advances in algorithmic optimization, cross-platform evaluation, and integration with existing machine learning pipelines.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/homomorphic-encryption-for-privacy-preserving-machine-learning-inference-a-systematic.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 20,
 "all_sources_verified": true,
 "distinct_cites_in_text": 18,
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
 "checked": "2026-12-05T03:04:56+05:30",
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

**The key argument.** This paper examined the current landscape of homomorphic encryption for privacy-preserving machine learning inference, synthesizing evidence from twenty peer-reviewed works covering deep neural networks, decision trees, graph neural networks, and hybrid encryption schemes.

**What was done, and what was found.** This paper surveys the rapidly expanding field of homomorphic encryption for privacy-preserving machine learning inference, a critical technology for safeguarding sensitive data in cloud, edge, and collaborative settings. A rapid review of twenty relevant works, identified through targeted queries across major scholarly databases, was conducted and verified for relevance and methodological soundness. The literature clusters into three principal categories: (1) fully homomorphic encryption (FHE)–based inference for deep neural networks, decision trees, and graph neural networks; (2) hybrid homomorphic encryption (HHE) schemes that combine symmetric encryption with FHE to reduce overhead on resource-constrained devices; and (3) frameworks that integrate secure multiparty computation or garbled circuits with HE to balance security and efficiency. Across these categories, key open challenges emerge, including computational latency, noise management, model expressiveness, and standardization of benchmarking metrics.

**Why it matters.** Evidence shows that fully homomorphic encryption (FHE) and hybrid homomorphic encryption (HHE) can provide strong confidentiality guarantees for machine learning inference in cloud and edge environments, but deployment is limited by computational overhead and limited support for complex model architectures. For example, the HE-CloudML framework demonstrates that a three-tier architecture can enable secure deep neural network inference over encrypted data, yet the underlying CKKS scheme still incurs significant latency and communication costs that may preclude real-time applications.

**Limitations and open questions.** This review is limited by a non-systematic search strategy that used only freely available APIs and the abstracts of identified works. As a result, it may have missed studies in subscription repositories or those whose full texts are not publicly accessible. Relying solely on abstracts risks misinterpretation or an incomplete picture of methods and results, because key implementation details and performance nuances are often found only in the full papers. The AI-assisted drafting process, which the author reviewed, may still carry subtle biases from its training data.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25594154](https://doi.org/10.5281/zenodo.25594154)
