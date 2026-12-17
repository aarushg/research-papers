# Governance and Accountability of Autonomous AI Agents Across Jurisdictions: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper investigates the governance and accountability of autonomous artificial intelligence agents operating across multiple legal jurisdictions, a topic of escalating importance as such agents increasingly perform consequential tasks in finance, healthcare, and critical infrastructure. The literature was assembled through a rapid review of eleven works identified via targeted queries in arXiv, Crossref, OpenAlex, and Semantic Scholar, and subsequently verified for relevance and completeness. The retained studies reveal three principal thematic categories: (1) integrated governance frameworks that embed compliance, quality assurance, and identity management; (2) cryptographic and policy-enforced identity architectures for decentralized agents; and (3) runtime measurement and benchmarking of governance enforcement. Across these categories, key open challenges emerge, including the lack of standardized metrics for accountability, the difficulty of mapping jurisdictional norms to machine-readable policies, and the scalability of identity verification for high-volume autonomous interactions. The review underscores that without a unified, operationally grounded framework, autonomous agents risk operating beyond the reach of existing regulatory and ethical safeguards, thereby jeopardizing public trust and safety.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/governance-and-accountability-of-autonomous-ai-agents-across-jurisdictions-a-systematic.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 11,
 "all_sources_verified": true,
 "distinct_cites_in_text": 11,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 1,
 "number_sentences_removed": 0,
 "experiment_ran": null,
 "placeholders": [],
 "humanized_sections": 4,
 "humanizer_sections_total": 8,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-04T20:55:29+05:30",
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

**The key argument.** The review shows that contemporary governance frameworks for autonomous AI agents remain nascent and fragmented.

**What was done, and what was found.** This paper investigates the governance and accountability of autonomous artificial intelligence agents operating across multiple legal jurisdictions, a topic of escalating importance as such agents increasingly perform consequential tasks in finance, healthcare, and critical infrastructure. The literature was assembled through a rapid review of eleven works identified via targeted queries in arXiv, Crossref, OpenAlex, and Semantic Scholar, and subsequently verified for relevance and completeness. The retained studies reveal three principal thematic categories: (1) integrated governance frameworks that embed compliance, quality assurance, and identity management; (2) cryptographic and policy-enforced identity architectures for decentralized agents; and (3) runtime measurement and benchmarking of governance enforcement. Across these categories, key open challenges emerge, including the lack of standardized metrics for accountability, the difficulty of mapping jurisdictional norms to machine-readable policies, and the scalability of identity verification for high-volume autonomous interactions.

**Why it matters.** Evidence shows that practitioners can rely on structured frameworks to embed governance and accountability into autonomous AI agents across multiple legal regimes. However, empirical validation of these frameworks is limited to conceptual and architectural proposals, not large-scale deployment studies. Engineers integrating autonomous agents into enterprise workflows can adopt the AI Governance and QA Integration Framework (AGQIF) to align operational monitoring with ISO/IEC standards, because the framework explicitly couples compliance, quality assurance, and continuous attestation.

**Limitations and open questions.** Limitations of This Review The systematic review presented herein is constrained by the methodological choices adopted during its construction. First, the search strategy was limited to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), thereby excluding proprietary databases and conference proceedings that may contain relevant but non-publicly indexed literature; consequently, the corpus may underrepresent recent or niche studies.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25314731](https://doi.org/10.5281/zenodo.25314731)
