# Security of eBPF-Based Observability and Enforcement in Linux: A Systematization of Knowledge and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-07 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
This paper examines the security implications of using extended Berkeley Packet Filter (eBPF) for observability and enforcement on Linux, a topic that has become more relevant as containerized and cloud-native workloads grow. A rapid literature review was carried out, searching major scholarly databases with focused terms and filtering for relevance, which produced fourteen peer-reviewed studies that together describe the current state of eBPF-based security. The selected studies were grouped into three principal categories: (1) dynamic confinement and observability frameworks that combine eBPF with traditional kernel primitives; (2) real-time intrusion detection and policy enforcement engines that use eBPF's in-kernel execution; and (3) systematic surveys that map eBPF's cybersecurity potential across networking, container, and microservice contexts. Across these categories, several open challenges appear, such as the need for formal verification of eBPF programs, mitigation of stateful policy-enforcement vulnerabilities, and the creation of standardized evaluation methods. The paper concludes that eBPF provides powerful, low-overhead security capabilities, but widespread adoption will depend on addressing these gaps to deliver robust, provable protection for modern Linux deployments.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/security-of-ebpf-based-observability-and-enforcement-in-linux-a-systematization-of.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 14,
 "all_sources_verified": true,
 "distinct_cites_in_text": 13,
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
 "checked": "2026-12-07T00:46:25+05:30",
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

**The key argument.** The literature shows that Extended Berkeley Packet Filter technology has moved from a packet-filtering mechanism to a versatile kernel-level platform for observability and enforcement, as shown by the range of applications in the reviewed works.

**What was done, and what was found.** This paper examines the security implications of using extended Berkeley Packet Filter (eBPF) for observability and enforcement on Linux, a topic that has become more relevant as containerized and cloud-native workloads grow. A rapid literature review was carried out, searching major scholarly databases with focused terms and filtering for relevance, which produced fourteen peer-reviewed studies that together describe the current state of eBPF-based security. The selected studies were grouped into three principal categories: (1) dynamic confinement and observability frameworks that combine eBPF with traditional kernel primitives; (2) real-time intrusion detection and policy enforcement engines that use eBPF's in-kernel execution; and (3) systematic surveys that map eBPF's cybersecurity potential across networking, container, and microservice contexts. Across these categories, several open challenges appear, such as the need for formal verification of eBPF programs, mitigation of stateful policy-enforcement vulnerabilities, and the creation of standardized evaluation methods.

**Why it matters.** The reviewed evidence indicates that eBPF can be leveraged to embed security and observability logic directly within the kernel without requiring recompilation of the operating system, thereby simplifying deployment across heterogeneous containerized environments . This capability is particularly valuable for practitioners who must enforce fine-grained policies in real time, as demonstrated by the Provable Security Passport Engine, which attaches a 512-bit policy bitmask to each kernel task structure to mitigate TOCTOU race conditions.

**Limitations and open questions.** Limitations of This Review The literature review search was limited to freely accessible APIs—arXiv, Crossref, OpenAlex, and Semantic Scholar—so studies only in commercial databases may have been omitted. The extraction relied only on abstracts, so detailed methodological information or results that appear only in full papers were excluded, which could leave some security mechanisms or performance evaluations underrepresented. The AI-assisted drafting process was reviewed and finalized by the author. Nonetheless, omission of critical literature or misinterpretation of abstracts remains possible, so readers should verify conclusions against the full texts of the cited works.

**Questions you may get, and short answers.**

- *Did you run a new experiment or collect new data?* The paper is a literature review; unless the text says otherwise, no new experiment is reported.
- *Did the author read the full cited papers?* The paper states that the drafting model saw abstracts, not full texts. Read the original works before relying on a specific claim.
- *Is this a complete systematic review?* Check the method section: many of these reviews are rapid and non-exhaustive, and search only free public indexes.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.25679829](https://doi.org/10.5281/zenodo.25679829)
