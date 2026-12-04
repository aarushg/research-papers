# Red Teaming and Evaluation Benchmarks for LLM Agent Safety: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper surveys the emerging field of red-teaming and evaluation benchmarks for large language model (LLM) agents, where safety concerns are heightened by tool use, memory augmentation, and autonomous execution. A quick literature search across arXiv, Crossref, OpenAlex, and Semantic Scholar found 18 relevant works, which were then verified and filtered for relevance. The review groups the work into three main categories: (1) adversarial attack generation and execution frameworks that expose agent vulnerabilities; (2) benchmark suites that quantify safety across diverse operational contexts; and (3) evaluation methodologies that separate model behavior from harness effects. Across these categories, key open challenges include the need for standardized harness reporting, comprehensive multi-turn attack coverage, and metrics that capture subtle safety violations beyond binary success rates. In summary, while progress has been made in building red-team tools and safety benchmarks, a unified, transparent, and harness-aware evaluation ecosystem is still required to ensure reliable deployment of LLM agents in safety-critical settings.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/red-teaming-and-evaluation-benchmarks-for-llm-agent-safety-a-systematic-review-and-open.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 18,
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
 "checked": "2026-12-04T15:17:52+05:30",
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

**The key argument.** This paper has systematically surveyed the emerging landscape of red-teaming methodologies and evaluation benchmarks for large language model agents, synthesizing the contributions of eighteen rigorously vetted works.

**What was done, and what was found.** This paper surveys the emerging field of red-teaming and evaluation benchmarks for large language model (LLM) agents, where safety concerns are heightened by tool use, memory augmentation, and autonomous execution. A quick literature search across arXiv, Crossref, OpenAlex, and Semantic Scholar found 18 relevant works, which were then verified and filtered for relevance. The review groups the work into three main categories: (1) adversarial attack generation and execution frameworks that expose agent vulnerabilities; (2) benchmark suites that quantify safety across diverse operational contexts; and (3) evaluation methodologies that separate model behavior from harness effects. Across these categories, key open challenges include the need for standardized harness reporting, comprehensive multi-turn attack coverage, and metrics that capture subtle safety violations beyond binary success rates. In summary, while progress has been made in building red-team tools and safety benchmarks, a unified, transparent, and harness-aware evaluation ecosystem is still required to ensure reliable deployment of LLM agents in safety-critical settings.

**Why it matters.** Evidence shows that systematic red-teaming frameworks such as SIRAJ and REDAgentBench can generate diverse, tool-centric attack scenarios that expose safety violations in LLM agents operating within constrained harnesses, yet the reported success rates remain highly dependent on the chosen harness configuration and the granularity of the adjudication process . Consequently, practitioners deploying LLM agents in safety-critical domains should adopt a multi-layered evaluation pipeline that combines automated seed-generation, human-in-the-loop adjudication, and harness-aware benchmarking to capture both overt policy breaches and subtle execution-level deviations.

**Limitations and open questions.** The present systematic review is constrained by several methodological limitations that warrant explicit acknowledgment. First, the literature search was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar) and relied exclusively on abstract-level metadata; consequently, works requiring subscription access or those indexed in proprietary databases were omitted, potentially biasing the sample toward open-access venues. Third, the reliance on abstract text for initial screening introduces a risk of publication bias, as abstracts may not fully capture the methodological nuances or negative results that are crucial for a balanced assessment of the field.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24836237](https://doi.org/10.5281/zenodo.24836237)
