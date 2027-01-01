# Access Control Policy Mining and Verification in ABAC: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-20 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This study reviews 16 papers on mining and verifying Attribute-Based Access Control (ABAC) policies, which are essential for fine-grained, context-aware security in distributed systems. We searched arXiv, Crossref, OpenAlex, and Semantic Scholar, then filtered for relevance. The papers fall into three main groups: 1) automated synthesis with machine learning and large language models, 2) formal verification and evaluation frameworks that ensure policy correctness, and 3) practical deployment issues such as missing attributes and federated policy management. Across these groups, key challenges include scaling to large attribute spaces, handling incomplete or adversarial data, and integrating with infrastructure-as-code pipelines. Although algorithmic progress exists, a single scalable and verifiable framework for ABAC policy mining is still lacking, pointing to directions for future work.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/access-control-policy-mining-and-verification-in-abac-a-systematic-review-and-open.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 16,
 "all_sources_verified": true,
 "distinct_cites_in_text": 14,
 "cites_removed_invalid": 2,
 "quote_sentences_removed": 1,
 "number_sentences_removed": 0,
 "experiment_ran": null,
 "placeholders": [],
 "humanized_sections": 7,
 "humanizer_sections_total": 8,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-20T00:39:49+05:30",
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

**The key argument.** This paper systematically examines the current state of research on attribute-based access control policy mining and verification.

**What was done, and what was found.** This study reviews 16 papers on mining and verifying Attribute-Based Access Control (ABAC) policies, which are essential for fine-grained, context-aware security in distributed systems. We searched arXiv, Crossref, OpenAlex, and Semantic Scholar, then filtered for relevance. The papers fall into three main groups: 1) automated synthesis with machine learning and large language models, 2) formal verification and evaluation frameworks that ensure policy correctness, and 3) practical deployment issues such as missing attributes and federated policy management. Across these groups, key challenges include scaling to large attribute spaces, handling incomplete or adversarial data, and integrating with infrastructure-as-code pipelines. Although algorithmic progress exists, a single scalable and verifiable framework for ABAC policy mining is still lacking, pointing to directions for future work. These queries were executed against four freely accessible scholarly indexes—arXiv, Crossref, OpenAlex, and Semantic Scholar—ensuring broad coverage of both preprint and peer-reviewed material.

**Why it matters.** The systematic review of Attribute-Based Access Control (ABAC) policy mining and verification demonstrates that contemporary techniques can substantially reduce the manual effort required to transition from legacy models such as Role-Based Access Control (RBAC) or Access Control Lists (ACLs) to ABAC, yet the evidence also highlights persistent gaps that practitioners must address.

**Limitations and open questions.** The systematic review presented herein is constrained by several methodological limitations that warrant explicit acknowledgment. First, the search strategy was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, and Semantic Scholar), thereby excluding proprietary databases and conference proceedings that may contain relevant studies; consequently, the evidence base may be incomplete. Second, the screening process relied exclusively on abstract text, which, while efficient, risks overlooking nuanced methodological details or contextual factors that are only evident in the full articles.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25870290](https://doi.org/10.5281/zenodo.25870290)
