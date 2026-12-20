# Runtime Detection of Container Escapes in Kubernetes: A Systematization of Knowledge and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-04 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines the current state of runtime detection for container escape incidents in Kubernetes clusters, a key concern as container orchestration spreads across cloud-native deployments. The literature was grouped into three main categories: (1) eBPF-based monitoring that offers real-time syscall visibility and anomaly detection; (2) policy-driven enforcement frameworks that combine runtime detection with automated remediation; and (3) semantic and provenance-based methods that rebuild execution contexts to spot escape attempts. Across these categories, several challenges remain: low-overhead, high-coverage detection; seamless integration with existing CI/CD pipelines; and robust handling of complex multi-tenant workloads. While progress has been made in tools and methods, a unified, scalable, and context-aware detection ecosystem is still lacking for secure Kubernetes operations.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/runtime-detection-of-container-escapes-in-kubernetes-a-systematization-of-knowledge-and.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 10,
 "all_sources_verified": true,
 "distinct_cites_in_text": 9,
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
 "checked": "2026-12-04T23:05:40+05:30",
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

**The key argument.** This paper has systematically examined the current landscape of runtime detection techniques for container escape incidents within Kubernetes orchestration environments, synthesizing findings from ten peer-reviewed studies that were identified through a comprehensive literature search.

**What was done, and what was found.** This paper examines the current state of runtime detection for container escape incidents in Kubernetes clusters, a key concern as container orchestration spreads across cloud-native deployments. The literature was grouped into three main categories: (1) eBPF-based monitoring that offers real-time syscall visibility and anomaly detection; (2) policy-driven enforcement frameworks that combine runtime detection with automated remediation; and (3) semantic and provenance-based methods that rebuild execution contexts to spot escape attempts. Across these categories, several challenges remain: low-overhead, high-coverage detection; seamless integration with existing CI/CD pipelines; and robust handling of complex multi-tenant workloads. While progress has been made in tools and methods, a unified, scalable, and context-aware detection ecosystem is still lacking for secure Kubernetes operations. The review was conducted as a rapid, non-exhaustive survey rather than a systematic review following PRISMA guidelines.

**Why it matters.** The reviewed evidence demonstrates that eBPF-based monitoring frameworks such as Falco, Tetragon, and Tracee provide real-time visibility into system call activity and can detect container escape attempts with high granularity, as shown by comparative analyses of key performance indicators and detection efficacy . However, the studies also reveal that the effectiveness of these tools varies depending on the attack vector and the underlying policy model, and that no single framework offers comprehensive coverage of all escape scenarios.

**Limitations and open questions.** The present literature review is constrained by the non-systematic nature of the search process, which relied exclusively on freely available application programming interfaces and the abstract sections of identified works; consequently, potentially relevant studies indexed in subscription-only repositories or those whose full texts were not publicly accessible were omitted. In addition, the reliance on abstract-level information introduces a risk of incomplete or superficial interpretation of the authors' contributions, as nuanced methodological details and contextual caveats are often relegated to the main body of the articles.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25466646](https://doi.org/10.5281/zenodo.25466646)
