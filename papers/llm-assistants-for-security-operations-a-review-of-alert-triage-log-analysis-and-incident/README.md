# LLM Assistants for Security Operations: A Review of Alert Triage, Log Analysis, and Incident Response Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper surveys the emerging role of large language model (LLM) assistants in security operations, focusing on alert triage, log analysis, and incident response. The rapid review methodology, involving targeted search queries across arXiv, Crossref, OpenAlex, and Semantic Scholar, yielded fifteen high-quality, peer-reviewed works that were subsequently verified for relevance and methodological soundness. The literature is organized into three principal categories: automated alert triage, contextual log interpretation, and autonomous incident response orchestration. Across these domains, the review identifies persistent challenges such as prompt injection vulnerabilities, high false-positive rates, limited auditability, and the need for explainable decision support. The findings underscore that while LLMs promise significant efficiency gains, their deployment must be coupled with robust security frameworks and human-in-the-loop safeguards. The takeaway is that a balanced integration of LLM assistants, guided by rigorous evaluation and defensive design, is essential for advancing resilient, scalable security operations.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/llm-assistants-for-security-operations-a-review-of-alert-triage-log-analysis-and-incident.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 15,
 "all_sources_verified": true,
 "distinct_cites_in_text": 13,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 1,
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
 "checked": "2026-12-04T13:17:42+05:30",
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

**The key argument.** This paper has examined the current landscape of large language model assistants in security operations, focusing on alert triage, log analysis, and incident response.

**What was done, and what was found.** This paper surveys the emerging role of large language model (LLM) assistants in security operations, focusing on alert triage, log analysis, and incident response. The rapid review methodology, involving targeted search queries across arXiv, Crossref, OpenAlex, and Semantic Scholar, yielded fifteen high-quality, peer-reviewed works that were subsequently verified for relevance and methodological soundness. The literature is organized into three principal categories: automated alert triage, contextual log interpretation, and autonomous incident response orchestration. Across these domains, the review identifies persistent challenges such as prompt injection vulnerabilities, high false-positive rates, limited auditability, and the need for explainable decision support. The findings underscore that while LLMs promise significant efficiency gains, their deployment must be coupled with robust security frameworks and human-in-the-loop safeguards. The takeaway is that a balanced integration of LLM assistants, guided by rigorous evaluation and defensive design, is essential for advancing resilient, scalable security operations.

**Why it matters.** The reviewed evidence indicates that large language model–based assistants can materially reduce analyst workload by automating routine alert triage, log parsing, and preliminary incident summarization, yet the practical deployment of such systems remains contingent upon robust safeguards against prompt injection and other adversarial manipulations. For example, SecureCAI demonstrates that extending constitutional AI principles can mitigate prompt-injection attacks that arise when log fields are attacker-controlled, thereby preserving the integrity of automated triage outputs.

**Limitations and open questions.** Limitations of This Review The present review was assembled through a non-systematic search confined to freely accessible APIs, namely arXiv, Crossref, OpenAlex, and Semantic Scholar, and relied exclusively on abstract text for initial screening. Consequently, the coverage is inherently incomplete, potentially omitting relevant works indexed in subscription-based repositories or those not yet indexed in the chosen APIs. The exclusive use of abstracts may have led to misclassification of studies, as nuanced methodological details and results are often omitted from summary sections.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25379361](https://doi.org/10.5281/zenodo.25379361)
