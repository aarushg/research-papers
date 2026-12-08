# Workload Identity and Secretless Authentication in Cloud-Native Systems: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines workload identity and secretless authentication in cloud-native ecosystems, especially as microservices, containers, and platforms like Kubernetes grow. A quick search of arXiv, Crossref, OpenAlex, and Semantic Scholar produced twelve relevant papers after filtering for relevance. The findings fall into three main groups: (1) identity-centric models that replace static secrets with dynamic, cryptographically verified tokens; (2) policy-driven federation that allows cross-cloud authentication without persistent credentials; and (3) adaptive Zero Trust frameworks that keep validating workload identities as containers change. Across these groups, key challenges remain: managing token lifecycles at scale, aligning different identity standards, and embedding automated policy enforcement into CI/CD pipelines. Secretless authentication looks promising for resilient, scalable security, but more work is needed to standardize practices, measure performance trade-offs, and integrate these mechanisms into existing cloud-native workflows.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/workload-identity-and-secretless-authentication-in-cloud-native-systems-a-systematic.pptx`: presentation slides with speaker notes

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
 "quote_sentences_removed": 2,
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
 "checked": "2026-12-04T09:04:37+05:30",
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

**The key argument.** This systematic review demonstrates that workload identity and secretless authentication are increasingly adopted as foundational elements of Zero Trust architectures in cloud-native environments, yet they remain contingent upon the maturity of federation standards, token-management frameworks, and policy-driven automation.

**What was done, and what was found.** This paper examines workload identity and secretless authentication in cloud-native ecosystems, especially as microservices, containers, and platforms like Kubernetes grow. A quick search of arXiv, Crossref, OpenAlex, and Semantic Scholar produced twelve relevant papers after filtering for relevance. The findings fall into three main groups: (1) identity-centric models that replace static secrets with dynamic, cryptographically verified tokens; (2) policy-driven federation that allows cross-cloud authentication without persistent credentials; and (3) adaptive Zero Trust frameworks that keep validating workload identities as containers change. Across these groups, key challenges remain: managing token lifecycles at scale, aligning different identity standards, and embedding automated policy enforcement into CI/CD pipelines. Secretless authentication looks promising for resilient, scalable security, but more work is needed to standardize practices, measure performance trade-offs, and integrate these mechanisms into existing cloud-native workflows.

**Why it matters.** The reviewed evidence indicates that workload identity federation combined with OpenID Connect provides a viable secretless authentication pathway that aligns with Zero Trust principles, as demonstrated by the multi-cloud framework proposed by Deochake et al. The framework's reliance on cryptographically-verified, short-lived tokens eliminates the need for persistent private keys, thereby reducing the attack surface associated with static credentials. However, the studies do not quantify performance overhead or scalability limits in large-scale deployments, leaving practitioners uncertain about the impact on latency or throughput in high-traffic microservice environments.

**Limitations and open questions.** The limitations of this systematic review are multifaceted and arise primarily from the methodological choices made during the literature search and selection process. First, the search was confined to freely accessible APIs (arXiv, Crossref, OpenAlex, Semantic Scholar), which inevitably excludes proprietary or subscription-based repositories that may contain relevant studies; consequently, the review may underrepresent recent or high-impact works that are not indexed in these open platforms.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24977051](https://doi.org/10.5281/zenodo.24977051)
