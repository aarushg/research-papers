# A Survey of Software Supply-Chain Security for Machine Learning Models and Datasets

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper surveys the emerging domain of software supply-chain security for machine-learning models and datasets, a critical concern as ML components increasingly permeate software systems across domains such as natural language processing, computer vision, and healthcare. A rapid literature review was conducted using search queries focused on model provenance, dataset integrity, and regulatory compliance, retrieving 20 relevant works from arXiv, Crossref, OpenAlex, and Semantic Scholar after verification and relevance filtering. The survey identifies three principal categories of risk: (1) model supply-chain vulnerabilities arising from outsourced training and pre-trained model reuse, (2) dataset provenance and integrity challenges that enable data poisoning and privacy violations, and (3) regulatory and compliance gaps that hinder traceability and accountability. Key open challenges include the lack of standardized documentation for model lineage, limited tooling for automated provenance auditing, and the need for harmonized compliance frameworks that address both technical and legal dimensions. The takeaway is that robust supply-chain security for ML demands coordinated efforts across tooling, standards, and policy to safeguard the integrity and trustworthiness of AI-enabled systems.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/a-survey-of-software-supply-chain-security-for-machine-learning-models-and-datasets.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 20,
 "all_sources_verified": true,
 "distinct_cites_in_text": 15,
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
 "checked": "2026-12-04T05:26:47+05:30",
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

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25554613](https://doi.org/10.5281/zenodo.25554613)
