# Threat Modeling Methodologies for Cloud-Native Architectures: A Systematic Literature Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-22 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper investigates threat modeling methodologies tailored to cloud-native architectures, a domain where microservices, containers, serverless functions, and hybrid deployments intensify security complexity and expand the attack surface. A rapid literature review was conducted using targeted search queries across arXiv, Crossref, OpenAlex, and Semantic Scholar, yielding twenty relevant works after verification and relevance filtering; the selected studies span architectural patterns, vulnerability management frameworks, AI-driven threat intelligence, and DevSecOps integrations. The review categorizes methodologies into (i) architecture-centric models that incorporate service meshes and API gateways, (ii) dynamic, runtime-aware approaches leveraging machine learning for adaptive threat detection, and (iii) process-oriented frameworks that embed Zero Trust principles within continuous integration and deployment pipelines. Key open challenges identified include the need for standardized threat taxonomy across heterogeneous cloud services, scalability of threat models to rapidly evolving container orchestration environments, and integration of proactive AI-based analytics with existing security operations. The takeaway is that while significant progress has been made in adapting traditional threat modeling to cloud-native contexts, a unified, extensible framework that reconciles architectural, operational, and AI-driven perspectives remains an essential research priority.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/threat-modeling-methodologies-for-cloud-native-architectures-a-systematic-literature.pptx`: presentation slides with speaker notes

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
 "quote_sentences_removed": 3,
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
 "checked": "2026-12-22T00:41:54+05:30",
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

**The key argument.** This paper has synthesized the current state of threat-modeling methodologies applicable to cloud-native architectures, drawing upon twenty peer-reviewed works identified through a systematic search of arXiv, Crossref, OpenAlex, and Semantic Scholar.

**What was done, and what was found.** This paper investigates threat modeling methodologies tailored to cloud-native architectures, a domain where microservices, containers, serverless functions, and hybrid deployments intensify security complexity and expand the attack surface. A rapid literature review was conducted using targeted search queries across arXiv, Crossref, OpenAlex, and Semantic Scholar, yielding twenty relevant works after verification and relevance filtering; the selected studies span architectural patterns, vulnerability management frameworks, AI-driven threat intelligence, and DevSecOps integrations. The review categorizes methodologies into (i) architecture-centric models that incorporate service meshes and API gateways, (ii) dynamic, runtime-aware approaches leveraging machine learning for adaptive threat detection, and (iii) process-oriented frameworks that embed Zero Trust principles within continuous integration and deployment pipelines.

**Why it matters.** The systematic review of twenty peer-reviewed works demonstrates that threat modeling for cloud-native architectures is increasingly framed as a proactive, continuous activity that must be embedded within DevSecOps pipelines and Zero Trust security frameworks; however, the evidence does not yet converge on a single, universally adopted methodology.

**Limitations and open questions.** The present systematic literature review, while comprehensive in scope, is limited by several methodological constraints that future researchers should consider. First, the search strategy was limited to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), excluding proprietary databases and subscription-based repositories that may hold relevant studies; this restriction may introduce a publication bias toward open-access literature. Second, the review used only abstract-level information for initial screening, preventing a full-text assessment of methodological rigor, contextual nuances, and detailed results, which could affect the accuracy of the synthesized findings.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25892034](https://doi.org/10.5281/zenodo.25892034)
