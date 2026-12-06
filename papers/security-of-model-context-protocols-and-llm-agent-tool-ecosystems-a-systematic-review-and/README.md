# Security of Model Context Protocols and LLM Agent Tool Ecosystems: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-03 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Security of the Model Context Protocol and LLM agent tool ecosystems is increasingly critical as autonomous agents become ubiquitous across industries. The rapid proliferation of the Model Context Protocol (MCP) has outpaced the development of robust security practices. This paper surveys sixteen peer-reviewed and preprint works found through a rapid literature search of arXiv, Crossref, OpenAlex, and Semantic Scholar. Relevance filtering isolated studies that explicitly address MCP vulnerabilities, tool poisoning, and agent-centric threat models. The review identifies three principal categories of risk: protocol-level weaknesses that enable privilege escalation, tool-level attacks that subvert agent behavior, and supply-chain exposures arising from community-authored skills. Open challenges include formal verification of MCP specifications, dynamic trust-boundary enforcement, and scalable defense-in-depth frameworks. The takeaway is that, without a coordinated zero-trust architecture and rigorous validation of tool ecosystems, the promise of LLM agents remains vulnerable to increasingly sophisticated adversaries.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/security-of-model-context-protocols-and-llm-agent-tool-ecosystems-a-systematic-review-and.pptx`: presentation slides with speaker notes

## Method
Rapid, non-systematic literature review. Every cited work was machine-verified (DOI, arXiv id or URL) before citation; see `sources.json`.

## Verification report
```json
{
 "kind": "survey",
 "sources_verified": 16,
 "all_sources_verified": true,
 "distinct_cites_in_text": 15,
 "cites_removed_invalid": 0,
 "quote_sentences_removed": 1,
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
 "checked": "2026-12-03T16:53:38+05:30",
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

**The key argument.** The Model Context Protocol (MCP) and the tool ecosystems around LLM agents have grown faster than the security practices around them. The paper reviews the reported risks and argues that conventional authentication or encryption alone does not cover them, and that the ecosystem still lacks a formally checked, widely agreed security framework.

**What was done, and what was found.** This is a rapid literature review of sixteen works found on arXiv, Crossref, OpenAlex, and Semantic Scholar, included only if they had a DOI, arXiv id, or URL, and screened at the abstract level. The review groups risk into three categories: protocol-level weaknesses that can lead to privilege escalation, tool-level attacks that subvert agent behavior (including tool poisoning), and supply-chain exposure from community-authored skills. It also notes preference-manipulation and taint-style exploits discussed in the recent literature. Defensive proposals named in the review, such as a Zero-Trust proof-gated agent architecture and MCP-Guard, are described as early layered attempts that still rest on assumptions about server behavior and do not fully handle dynamic, delegated agent–tool relationships.

**Why it matters.** MCP is becoming a common way for agents to call tools. If the protocol and the tool supply chain are weak, a successful attack is not just a bad completion — it can change what tools an agent is willing to invoke. The paper’s closing emphasis is on formal verification of MCP-like specifications, runtime trust boundaries, and defense in depth.

**Limitations and open questions.** The search used only public APIs. Only abstracts were read, so details that live only in the full papers — including some quantitative evaluations — are missing. The window is recent (the paper discusses 2025–2026 work) and may overweight new vulnerabilities. It is not a PRISMA systematic review. Open challenges listed include formally verifying MCP specifications, enforcing trust boundaries dynamically, and scalable defense-in-depth designs, plus missing pieces such as capability attestation and origin authentication for bidirectional sampling.

**Questions you may get, and short answers.**

- *Is this a new attack you demonstrated?* No. It is a review of existing work. The paper did not run new experiments.
- *Why isn’t HTTPS or a login enough?* The review’s synthesis is that the reported MCP and tool-ecosystem risks — prompt injection, tool poisoning, preference manipulation, and supply-chain compromise — are not removed by conventional authentication or encryption alone.
- *So should people stop using MCP?* The paper does not argue that. It argues for stronger, preferably formal, security guarantees as the ecosystem grows.
- *How complete is the survey?* Sixteen works, abstracts only, free indexes only. Readers should check the full texts of the cited papers before relying on a specific claim.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24885780](https://doi.org/10.5281/zenodo.24885780)
