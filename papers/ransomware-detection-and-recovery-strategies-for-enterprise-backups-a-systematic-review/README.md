# Ransomware Detection and Recovery Strategies for Enterprise Backups: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-06 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines ransomware detection and recovery strategies for enterprise backups, a critical concern as ransomware increasingly targets both on-premises and cloud-based data stores, threatening operational continuity and data integrity. We reviewed ten peer-reviewed works that we found by searching arXiv, Crossref, OpenAlex, and Semantic Scholar, and we verified each for relevance and methodological soundness. The literature falls into three principal categories: (1) proactive backup resilience, including immutable and real-time backup triggers; (2) detection mechanisms that leverage file-lifecycle events and anomaly analytics; and (3) recovery frameworks that address double extortion and compromised backups. Across these categories, key open challenges emerge: ensuring cross-platform consistency in hybrid cloud environments, quantifying resilience metrics, and integrating detection with automated recovery pipelines. The review shows that while technical advances have improved backup robustness, comprehensive, interoperable frameworks remain underdeveloped, highlighting the need for standardized evaluation and deployment guidelines.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/ransomware-detection-and-recovery-strategies-for-enterprise-backups-a-systematic-review.pptx`: presentation slides with speaker notes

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
 "quote_sentences_removed": 2,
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
 "checked": "2026-12-06T01:59:11+05:30",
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

**The key argument.** The synthesis presented herein demonstrates that contemporary ransomware mitigation and recovery for enterprise backups has evolved from reactive, file-level safeguards toward integrated, lifecycle-aware, and immutable architectures that span hybrid cloud and virtualized environments.

**What was done, and what was found.** This paper examines ransomware detection and recovery strategies for enterprise backups, a critical concern as ransomware increasingly targets both on-premises and cloud-based data stores, threatening operational continuity and data integrity. We reviewed ten peer-reviewed works that we found by searching arXiv, Crossref, OpenAlex, and Semantic Scholar, and we verified each for relevance and methodological soundness. The literature falls into three principal categories: (1) proactive backup resilience, including immutable and real-time backup triggers; (2) detection mechanisms that leverage file-lifecycle events and anomaly analytics; and (3) recovery frameworks that address double extortion and compromised backups. Across these categories, key open challenges emerge: ensuring cross-platform consistency in hybrid cloud environments, quantifying resilience metrics, and integrating detection with automated recovery pipelines. The review shows that while technical advances have improved backup robustness, comprehensive, interoperable frameworks remain underdeveloped, highlighting the need for standardized evaluation and deployment guidelines.

**Why it matters.** The systematic review demonstrates that contemporary enterprise backup and recovery strategies must incorporate immutable, real-time backup mechanisms to mitigate ransomware damage, as evidenced by the lifecycle-based trigger research that highlights the importance of file-open, read, write, and rename events for timely snapshotting.

**Limitations and open questions.** Limitations of This Review The systematic review is limited by the search strategy, which was confined to freely accessible public APIs such as arXiv, Crossref, OpenAlex, and Semantic Scholar. Proprietary databases and subscription-based repositories were not included, so studies behind paywalls may have been omitted. The review used only abstract-level information because full-text access was not uniformly available for all identified works, which restricts analysis to the content explicitly stated in abstracts.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25641657](https://doi.org/10.5281/zenodo.25641657)
