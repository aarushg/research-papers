# Local vs Cloud Deployment of Large Language Models: A Review of Privacy Controls

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines the privacy implications of deploying large language models (LLMs) locally or in the cloud, a subject that has become increasingly important as LLMs enter regulated fields such as healthcare, finance, and cybersecurity. We performed a rapid literature review, searching major scholarly indexes for terms related to local deployment, cloud-based privacy controls, and hybrid architectures. After filtering for relevance and verifiability, we retained seventeen works. The findings are grouped into three main categories: (1) privacy risks associated with cloud-hosted inference, such as data exfiltration and regulatory non-compliance; (2) mitigation strategies for local deployment, including on-premise inference, differential privacy, and federated learning; and (3) hybrid and zero-trust architectures that combine edge and cloud resources while maintaining confidentiality. Key open challenges are quantifying privacy leakage, standardizing compliance metrics, and balancing performance with security. The main conclusion is that local deployment provides stronger privacy guarantees, but practical constraints mean that effective solutions will need to blend robust privacy-preserving techniques into cloud-based LLM workflows.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/local-vs-cloud-deployment-of-large-language-models-a-review-of-privacy-controls.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 17,
 "all_sources_verified": true,
 "distinct_cites_in_text": 16,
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
 "checked": "2026-12-04T11:22:48+05:30",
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

**The key argument.** The synthesis of the reviewed literature demonstrates that local deployment of large language models offers a markedly stronger guarantee of privacy compliance than cloud-hosted alternatives, particularly in regulated domains such as healthcare, finance, and digital forensics, where the transmission of protected health information or sensitive financial data to external servers is prohibited.

**What was done, and what was found.** This paper examines the privacy implications of deploying large language models (LLMs) locally or in the cloud, a subject that has become increasingly important as LLMs enter regulated fields such as healthcare, finance, and cybersecurity. We performed a rapid literature review, searching major scholarly indexes for terms related to local deployment, cloud-based privacy controls, and hybrid architectures. After filtering for relevance and verifiability, we retained seventeen works. The findings are grouped into three main categories: (1) privacy risks associated with cloud-hosted inference, such as data exfiltration and regulatory non-compliance; (2) mitigation strategies for local deployment, including on-premise inference, differential privacy, and federated learning; and (3) hybrid and zero-trust architectures that combine edge and cloud resources while maintaining confidentiality. Key open challenges are quantifying privacy leakage, standardizing compliance metrics, and balancing performance with security.

**Why it matters.** The reviewed evidence indicates that local deployment of large language models can materially reduce the exposure of sensitive data to external entities, thereby mitigating risks associated with the transmission of protected health information, financial records, or proprietary code to cloud providers.

**Limitations and open questions.** Limitations of This Review This review was limited by a non-systematic search that used only freely accessible application programming interfaces and the abstract sections of identified works. Consequently, full-text studies behind paywalls or requiring institutional access were excluded, which may bias the sample toward articles that provide open abstracts . The manuscript was drafted with an AI language model and later reviewed and edited by the author to mitigate inadvertent errors. However, abstract content may still be subtly misinterpreted, so readers should consult the full texts of the cited works before drawing definitive conclusions from the synthesized findings.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25061429](https://doi.org/10.5281/zenodo.25061429)
