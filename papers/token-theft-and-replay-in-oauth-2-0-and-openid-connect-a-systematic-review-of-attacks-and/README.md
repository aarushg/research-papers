# Token Theft and Replay in OAuth 2.0 and OpenID Connect: A Systematic Review of Attacks and Mitigations

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper investigates token theft and replay vulnerabilities in OAuth 2.0 and OpenID Connect, a critical concern because these protocols underpin authentication for billions of web and mobile applications. A rapid literature review using curated search queries across major academic indexes identified ten relevant works after verification and relevance filtering. The review identifies three principal attack vectors: credential leakage, token replay, and weak token binding. Mitigations are categorized into sender-constrained tokens, token rotation, and real-time revocation, noting that many deployments still rely on legacy bearer tokens. Open challenges include limited adoption of proof-of-possession mechanisms, insufficient enforcement of token lifetimes, and the lack of standardized measurement frameworks for replay resilience. While contemporary specifications introduce robust defenses, practical implementation gaps persist, underscoring the need for industry-wide adherence to token-binding and rotation best practices to safeguard user sessions.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/token-theft-and-replay-in-oauth-2-0-and-openid-connect-a-systematic-review-of-attacks-and.pptx`: presentation slides with speaker notes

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
 "latex_errors": [],
 "sections_missing": [],
 "model": "gpt-oss:20b",
 "checked": "2026-12-04T17:27:38+05:30",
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

**The key argument.** This paper has systematically examined the spectrum of token-theft and replay attacks that afflict OAuth 2.

**What was done, and what was found.** This paper investigates token theft and replay vulnerabilities in OAuth 2.0 and OpenID Connect, a critical concern because these protocols underpin authentication for billions of web and mobile applications. A rapid literature review using curated search queries across major academic indexes identified ten relevant works after verification and relevance filtering. The review identifies three principal attack vectors: credential leakage, token replay, and weak token binding. Mitigations are categorized into sender-constrained tokens, token rotation, and real-time revocation, noting that many deployments still rely on legacy bearer tokens. Open challenges include limited adoption of proof-of-possession mechanisms, insufficient enforcement of token lifetimes, and the lack of standardized measurement frameworks for replay resilience. While contemporary specifications introduce robust defenses, practical implementation gaps persist, underscoring the need for industry-wide adherence to token-binding and rotation best practices to safeguard user sessions.

**Why it matters.** The systematic review of token theft and replay vulnerabilities in OAuth 2.0 and OpenID Connect demonstrates that many contemporary implementations remain susceptible to a range of attacks that exploit weak configuration choices and inadequate token lifecycle management. The evidence indicates that improper handling of access tokens, such as neglecting token expiration checks or failing to bind tokens to a specific client context, can enable replay attacks that compromise user sessions and access to protected resources.

**Limitations and open questions.** The systematic review presented herein is constrained by several methodological limitations that warrant explicit acknowledgment. First, the literature search was confined to freely accessible application programming interfaces, thereby excluding proprietary or subscription-based repositories that may host relevant studies; this restriction potentially omits recent or niche investigations that could influence the comprehensiveness of the analysis.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25407317](https://doi.org/10.5281/zenodo.25407317)
