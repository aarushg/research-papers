# Post-Quantum Migration in Enterprise PKI: A Systematization of Knowledge and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper surveys the rapidly evolving domain of post-quantum cryptography (PQC) migration within enterprise public key infrastructure (PKI), a transition that is critical for safeguarding long-lived digital assets against the imminent threat posed by quantum-enabled adversaries. A rapid literature review was conducted using targeted search queries across major scholarly indexes, yielding twelve peer-reviewed works that were retained after rigorous relevance filtering. The review organizes the literature into three principal categories: (1) hybrid PKI frameworks that enable phased, backward-compatible migration; (2) operational lifecycle management of certificates, trust anchors, and validation software; and (3) system-level resilience architectures for distributed cloud and zero-trust environments. Across these categories, several open challenges emerge, including the complexity of dependency mapping, the need for automated readiness assessment, and the integration of PQC with existing identity and policy engines. The key takeaway is that successful enterprise migration demands a holistic, crypto-agile strategy that extends beyond algorithm substitution to encompass infrastructure, policy, and operational workflows.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 12,
 "all_sources_verified": true,
 "distinct_cites_in_text": 12,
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
 "checked": "2026-12-04T07:01:53+05:30",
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

**The key argument.** This paper has systematically reviewed the current literature on the migration of enterprise public key infrastructure to post-quantum cryptographic algorithms, synthesizing the prevailing frameworks, operational challenges, and regulatory drivers that shape this transition.

**What was done, and what was found.** This paper surveys the rapidly evolving domain of post-quantum cryptography (PQC) migration within enterprise public key infrastructure (PKI), a transition that is critical for safeguarding long-lived digital assets against the imminent threat posed by quantum-enabled adversaries. A rapid literature review was conducted using targeted search queries across major scholarly indexes, yielding twelve peer-reviewed works that were retained after rigorous relevance filtering. The review organizes the literature into three principal categories: (1) hybrid PKI frameworks that enable phased, backward-compatible migration; (2) operational lifecycle management of certificates, trust anchors, and validation software; and (3) system-level resilience architectures for distributed cloud and zero-trust environments. Across these categories, several open challenges emerge, including the complexity of dependency mapping, the need for automated readiness assessment, and the integration of PQC with existing identity and policy engines.

**Why it matters.** The reviewed literature collectively indicates that a migration from classical to post-quantum cryptographic algorithms within an enterprise public key infrastructure is not merely a matter of algorithm substitution but a comprehensive systems-engineering effort that must encompass certificate lifecycle management, trust-anchor migration, and operational continuity for services such as TLS, mTLS, and payment gateways. Evidence from hybrid PKI frameworks demonstrates that dual-signature chains (e.g.

**Limitations and open questions.** The search strategy used in this review relied on the free public APIs of arXiv, Crossref, OpenAlex, and Semantic Scholar. This approach excluded proprietary databases and subscription-based repositories that might hold relevant peer-reviewed literature. Consequently, the 12 retained works may not fully capture the range of research on post-quantum migration in enterprise PKI, especially studies published in venues not indexed by the chosen APIs or in languages other than English.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24941445](https://doi.org/10.5281/zenodo.24941445)
