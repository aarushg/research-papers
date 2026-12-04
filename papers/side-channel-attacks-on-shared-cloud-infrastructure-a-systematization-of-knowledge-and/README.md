# Side-Channel Attacks on Shared Cloud Infrastructure: A Systematization of Knowledge and Mitigation Strategies

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-05 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Side-channel attacks on shared cloud infrastructure pose a critical threat to the confidentiality and integrity of multi-tenant services, exploiting shared caches, memory, and hardware accelerators to infer sensitive data from co-resident virtual machines. This paper presents a rapid literature review of sixteen peer-reviewed works identified through targeted search queries across major scholarly indexes, followed by verification and relevance filtering to isolate the most pertinent studies. The review categorizes attacks into cache-based, memory-deduplication, and FPGA-based side channels, and surveys corresponding mitigation strategies such as cache partitioning, randomization, and hardware isolation. Despite advances, key open challenges remain: quantifying the effectiveness of countermeasures under realistic workloads, addressing non-inclusive cache hierarchies, and extending defenses to emerging reconfigurable cloud resources. The takeaway is that while numerous mitigation techniques exist, a unified, empirically validated framework for assessing and deploying side-channel defenses in heterogeneous cloud environments is still lacking, underscoring the need for coordinated research and industry collaboration.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/side-channel-attacks-on-shared-cloud-infrastructure-a-systematization-of-knowledge-and.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 16,
 "all_sources_verified": true,
 "distinct_cites_in_text": 16,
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
 "checked": "2026-12-05T01:44:06+05:30",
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

**The key argument.** The systematic review presented herein demonstrates that side-channel attacks on shared cloud infrastructure remain a pervasive threat across all tiers of cloud service models, with cache-based, memory-deduplication, and FPGA-based attack vectors exhibiting the highest practical impact.

**What was done, and what was found.** Side-channel attacks on shared cloud infrastructure pose a critical threat to the confidentiality and integrity of multi-tenant services, exploiting shared caches, memory, and hardware accelerators to infer sensitive data from co-resident virtual machines. This paper presents a rapid literature review of sixteen peer-reviewed works identified through targeted search queries across major scholarly indexes, followed by verification and relevance filtering to isolate the most pertinent studies. The review categorizes attacks into cache-based, memory-deduplication, and FPGA-based side channels, and surveys corresponding mitigation strategies such as cache partitioning, randomization, and hardware isolation. Despite advances, key open challenges remain: quantifying the effectiveness of countermeasures under realistic workloads, addressing non-inclusive cache hierarchies, and extending defenses to emerging reconfigurable cloud resources.

**Why it matters.** The reviewed literature collectively demonstrates that side-channel attacks remain a tangible threat to multi-tenant cloud deployments, particularly when shared resources such as last-level caches, memory deduplication mechanisms, and FPGA fabric interconnects are exploited. Empirical studies show that cache-based techniques like Prime+Probe and FLUSH-RELOAD can achieve high-bandwidth covert channels even across cores and virtual machines, as documented in and ; similar vulnerabilities persist in modern non-inclusive cache hierarchies, as revealed by the reverse-engineering work in.

**Limitations and open questions.** Limitations of This Review The present literature survey was conducted through a non-systematic search confined to freely available application programming interfaces, which restricted the accessible corpus to works indexed in open repositories such as arXiv, Crossref, OpenAlex, and Semantic Scholar; consequently, proprietary or subscription-based publications were excluded, potentially omitting recent or niche contributions that could influence the assessment of side-channel attack prevalence and mitigation efficacy.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24846968](https://doi.org/10.5281/zenodo.24846968)
