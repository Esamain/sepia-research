---
layout: page.njk
title: Open Research
lede: The research methodology and materials behind Sepia Research are preregistered and shared openly through the Open Science Framework (OSF).
---
## Preregistered methodology
*Site-wide AI-use disclosure: see [Ethics](/ethics/#ai-use).*


The study design, protocol, screening, and analysis plan for the research program behind
Sepia Research are preregistered publicly: frozen, time-stamped, and never silently changed.

- **Registration (frozen):** `10.17605/OSF.IO/87D6A` → <a href="https://osf.io/87d6a/" rel="noopener">osf.io/87d6a</a>
- **Project (living components &amp; files):** <a href="https://osf.io/p2s9w/" rel="noopener">osf.io/p2s9w</a>

### What is registered
- Research protocol &amp; methods
- Screening and analysis plan
- Deliverables (reports, synthesis, appendices)
- Supporting data &amp; materials

### Why open
Transparency is part of the practice: the same standards we apply to client research
traceable sources, honest uncertainty, no overclaiming, apply to our own research. Open
preregistration means the plan is fixed and checkable, and the results are public.

> All OSF content is public and freely accessible. No protected or client data is included.

## Successor-track refresh (2026-12-27)

A successor-track evidence refresh was authorized 2026-12-26/27. It updated the
evidence layer **without changing the frozen registration** (87D6A remains the
immutable preregistered plan; the live project p2s9w carries the refreshed files).

### What the refresh added

- **Re-screen (stage 2):** ASReview v1.6.6 active-learning re-screen of the frozen
  2026-11-28 snapshot → 48 confirmed candidates (all already POL-03 appraised
  2026-11-08, 39 high / 9 moderate); 55 rejected; 10 needs-validation records
  adjudicated **10/10 rejected** with evidence chains (dual-LLM blind screen,
  Cohen's κ = 0.907; frozen human screen; Tavily cross-reference).
- **Stage-3 extraction:** 48/48 records extraction-verified in source (`verified_in_text`);
  full-text artifacts for 24 (phase-2 text set; browser-pass and EuropePMC
  subsets overlap that set); 23-column matrix; 307/307 cells
  verified verbatim in source; no fabricated cells (blanks = unknowns); sparse
  records flagged honestly (C0032, C0056, C0066, C0108, C0111).
- **Stage-4 synthesis refresh:** narrative updated with the fulltext evidence
  (SQ1–SQ7), the Ciste Riagáin / Síol Riagáin operating standard, limitations,
  and the RAISE v4 / trAIce AI-transparency appendix. Coverage note: full-text artifacts for 24/48 (browser-pass and EuropePMC
  overlap the phase-2 text set); all 48 rows verified in source text; extraction confidence 0.0 (unmeasured,
  per protocol, no overclaiming).

## Research report — refresh (2026-12-27)

The complete research report for the successor-track refresh, combining the narrative
synthesis (SQ1–SQ7), the PRISMA-ScR reporting, and the RAISE v4 / trAIce AI-transparency
appendix, is combined into one document and rendered below.

<div class="pdf-embed">
  <iframe src="/assets/RESEARCH_REPORT_REFRESH_20261227.pdf"
          title="Research report — successor-track refresh (2026-12-27), with Figure 1 (PRISMA flow)"
          loading="lazy"
          style="width:100%; height:80vh; border:1px solid #C9CDD4; border-radius:4px; background:#fff;"
          aria-label="Embedded PDF of the research report refresh (with Figure 1: PRISMA flow)"></iframe>
</div>
<p class="muted"><a href="/assets/RESEARCH_REPORT_REFRESH_20261227.pdf" download>Download the report (PDF)</a> (opens in your browser / PDF reader) · <a href="/assets/RESEARCH_REPORT_REFRESH_20261227_esLATAM.pdf" download>Versión en español (PDF)</a></p>

### Records (deliverables, on OSF project p2s9w)

The individual machine-readable records behind the refresh are public on the OSF
project (<a href="https://osf.io/p2s9w/" rel="noopener">osf.io/p2s9w</a>):

- <a href="https://osf.io/download/6b31d8dbb91bb46a4f6bbed6/" rel="noopener">Combined research report — refresh (Markdown + PDF, EN)</a>
- <a href="https://osf.io/download/6b31d8e58ca313cbe96bbd8d/" rel="noopener">Combined research report — refresh (PDF, Spanish)</a>
- <a href="https://osf.io/download/6b32a6c67c466e9f4aaed841/" rel="noopener">Synthesis refresh (Markdown)</a>
- <a href="https://osf.io/download/6b32a6bd374f815aec8d81af/" rel="noopener">PRISMA-ScR report refresh (Markdown)</a>
- <a href="https://osf.io/download/6b32a6c232ff1ec7bc332fa8/" rel="noopener">RAISE v4 / trAIce appendix (Markdown)</a>
- <a href="https://osf.io/download/6b32a6cad96f605fa0ae5526/" rel="noopener">Cross-theme tallies (JSON, 48 records)</a>
- <a href="/assets/PRISMA_FLOW_DIAGRAM_20261227.svg" download>PRISMA flow diagram — updated (SVG)</a> · <a href="/assets/PRISMA_FLOW_DIAGRAM_20261227_esLATAM.svg" download>en español (SVG)</a>

## Adopted baseline (2026-11-08, unchanged)

The originally adopted PRISMA-ScR report (2026-11-08, LuaLaTeX-rendered 2026-11-30)
remains the frozen baseline and is preserved. <a href="/assets/PRISMA_SCR_REPORT_LUALATEX_20261130.pdf">Download the baseline PDF</a>.

### Naming note

This report describes the operating standard for the research systems behind Sepia Research.
Those systems were renamed on 2026-11-30: **ERIS → Ciste Riagáin** and **GIS → Síol Riagáin**
(the Irish: *Ciste Riagáin* — Reagan's archive/chest; *Síol Riagáin* — Reagan's seed/lineage).
The 2026-11-08 report's wording predates that adoption and has been preserved unchanged; references
to "ERIS/GIS" in the text mean the same systems now published as Ciste Riagáin / Síol Riagáin.
All 2026-12-27 refresh text uses the current names; the legacy `eris_gis_relevance` column name is
retained only as historical schema.
