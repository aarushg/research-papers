# Memory Poisoning and Persistence Attacks on LLM Agents with Long-Term Memory: A Systematic Review and Open Challenges

**Aarush Gupta** (Independent Researcher) · [aarushg2@alumni.cmu.edu](mailto:aarushg2@alumni.cmu.edu) · 2026-12-03 · preprint draft, AI-assisted (see Acknowledgment in the paper)

## Abstract
Memory poisoning and persistence attacks on large-language-model agents with long-term memory constitute a rapidly expanding threat domain that undermines the reliability, safety, and trustworthiness of autonomous AI systems. This paper surveys twelve peer-reviewed and preprint works identified through a focused, rapid literature search across arXiv, Crossref, OpenAlex, and Semantic Scholar, yielding a curated set of studies that collectively illuminate the attack surface, defensive strategies, and governance considerations for writable, cross-session memory. The review categorizes attacks into direct memory writes, prompt-persistence, and indirect retrieval-based poisoning, and maps corresponding defenses---such as non-malleable memory, lineage verification, and structural safeguards---within a memory-lifecycle framework. Open challenges emerge around quantifying long-term influence, designing robust provenance mechanisms, and establishing industry-wide security standards. The takeaway is that, as LLM agents increasingly rely on persistent memory to achieve autonomy, a coordinated research agenda focused on lifecycle-aware defenses and governance is essential to mitigate memory-based vulnerabilities.

## Contents
- `paper.pdf` · `paper.tex` · `references.bib` (every entry has a checked DOI or URL; verification method per entry in `sources.json`)
- literature review only: no experiment, no new data
- `CITATION.cff`: GitHub shows "Cite this repository"
- `slides/memory-poisoning-and-persistence-attacks-on-llm-agents-with-long-term-memory-a-systematic.pptx`: presentation slides with speaker notes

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
 "quote_sentences_removed": 1,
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
 "checked": "2026-12-03T16:12:10+05:30",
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

**The key argument.** Once an LLM agent can keep writable memory across sessions, attackers can plant content that shapes later decisions. The paper surveys that attack surface and the defenses proposed so far, and argues that the field still needs a lifecycle-wide way to keep persistent memory from being silently altered.

**What was done, and what was found.** This is a rapid literature review, not a new experiment. Twelve works were found through a focused search of arXiv, Crossref, OpenAlex, and Semantic Scholar, kept only if they had a DOI, arXiv id, or URL, and screened at the abstract level. The review groups attacks into direct memory writes, prompt-persistence, and indirect retrieval-based poisoning, and maps defenses such as non-malleable memory, lineage verification, and structural safeguards onto a memory-lifecycle picture. It reports that a single adversarial memory write can, in the studies surveyed, propagate through later decisions, and that today’s defenses (mostly content checks or lineage checks) have limits in scale and robustness across different agent designs.

**Why it matters.** Persistent memory is what makes agents feel autonomous, but it also creates a new place to hide a lasting compromise — including follow-on actions such as unauthorized payments or data exfiltration, which the surveyed work discusses. The paper’s practical takeaway is that integrity needs to be thought about across the whole memory lifecycle, not only at the moment of a write.

**Limitations and open questions.** The search used only free APIs, so paywalled work is missing. Only abstracts were read, not full texts. It is a rapid review, not a PRISMA systematic review, and it may lean toward what is easy to find in open indexes. Open problems named in the paper include measuring long-term influence, building stronger provenance, agreeing industry standards, and designing a framework that keeps memory both useful and hard to subvert.

**Questions you may get, and short answers.**

- *Did you run an attack or collect new data?* No. This is a literature review. The paper states that no experiments were run and no new data are reported.
- *Is this a complete systematic review?* No. The authors call it a rapid, non-exhaustive review and screened abstracts only, not full papers.
- *What kinds of attacks does it cover?* Three groups: writing directly into memory, making a prompt persist, and poisoning what the agent retrieves later.
- *What should a builder do with this?* Treat writable cross-session memory as part of the attack surface, and look at lineage and non-malleable-memory ideas in the surveyed work — then read those papers in full, because this review is based on abstracts.

## How to cite
See `CITATION.cff`. Licence: paper CC BY 4.0; code MIT (`LICENSE-CODE`).

## DOI
[10.5281/zenodo.24860865](https://doi.org/10.5281/zenodo.24860865)
