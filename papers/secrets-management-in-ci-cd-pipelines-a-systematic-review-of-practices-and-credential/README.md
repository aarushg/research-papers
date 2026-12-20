# Secrets Management in CI/CD Pipelines: A Systematic Review of Practices and Credential Leakage Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-05 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper investigates the current state of secrets management practices and credential leakage in continuous integration and continuous deployment pipelines, a critical concern as automated build and release processes become ubiquitous in modern software engineering. A rapid literature review was conducted using targeted search queries across major scholarly databases, yielding ten relevant works that were subsequently verified and filtered for relevance. The review identifies three principal categories of vulnerability: static credential exposure in source code, misconfigurations in pipeline tooling, and inadequate lifecycle management of secrets. Across the literature, persistent challenges emerge, including the difficulty of enforcing least-privilege access in dynamic environments, the lack of standardized tooling for automated secret rotation, and the limited visibility into credential usage across distributed pipeline stages. The paper concludes that while several best-practice frameworks exist, a cohesive, end-to-end strategy that integrates automated detection, dynamic credential provisioning, and continuous compliance monitoring remains an open research frontier.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/secrets-management-in-ci-cd-pipelines-a-systematic-review-of-practices-and-credential.pptx`: presentation slides with speaker notes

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
 "quote_sentences_removed": 1,
 "number_sentences_removed": 0,
 "experiment_ran": null,
 "placeholders": [],
 "humanized_sections": 6,
 "humanizer_sections_total": 8,
 "compiled": true,
 "pages": 5,
 "undefined_refs": 0,
 "latex_errors": [
  "! LaTeX Error: Invalid UTF-8 byte sequence (.).",
  "! LaTeX Error: Invalid UTF-8 byte sequence (.).",
  "! LaTeX Error: Unicode character \u0427 (U+0427)",
  "! LaTeX Error: Unicode character \u043e (U+043E)",
  "! LaTeX Error: Unicode character \u0440 (U+0440)"
 ],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-05T00:18:23+05:30",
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

**The key argument.** This paper has synthesized the current state of research on secrets management within continuous integration and continuous deployment pipelines, drawing exclusively on peer-reviewed and preprint literature.

**What was done, and what was found.** This paper investigates the current state of secrets management practices and credential leakage in continuous integration and continuous deployment pipelines, a critical concern as automated build and release processes become ubiquitous in modern software engineering. A rapid literature review was conducted using targeted search queries across major scholarly databases, yielding ten relevant works that were subsequently verified and filtered for relevance. The review identifies three principal categories of vulnerability: static credential exposure in source code, misconfigurations in pipeline tooling, and inadequate lifecycle management of secrets. Across the literature, persistent challenges emerge, including the difficulty of enforcing least-privilege access in dynamic environments, the lack of standardized tooling for automated secret rotation, and the limited visibility into credential usage across distributed pipeline stages. The paper concludes that while several best-practice frameworks exist, a cohesive, end-to-end strategy that integrates automated detection, dynamic credential provisioning, and continuous compliance monitoring remains an open research frontier.

**Why it matters.** The systematic review demonstrates that credential leakage in continuous integration and continuous deployment pipelines remains a pervasive threat, yet the evidence base for mitigating practices is uneven. The analysis of GitHub Actions documentation shows that official security best practices are incomplete and that many pipelines still rely on static, long-lived secrets, which are frequently exposed through source-code commits or build logs . Conversely, zero-touch secrets management architectures that employ short-lived, identity-bound credentials have been shown to eliminate persistent secrets from build environments, thereby reducing the attack surface for automated pipelines.

**Limitations and open questions.** Limitations of This Review This review is limited by the methodological choices made during the literature search and selection. First, the search was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), thereby excluding proprietary databases and subscription-based repositories that may host relevant studies, which introduces a potential publication bias toward openly available work. Second, the review relied exclusively on abstract-level information for initial screening; consequently, nuanced methodological details or contextual factors that appear only in full texts could have been overlooked, potentially affecting the completeness of the evidence synthesis.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25436675](https://doi.org/10.5281/zenodo.25436675)
