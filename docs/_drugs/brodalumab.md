---
layout: default
title: Brodalumab
parent: AI Predictions (L5)
nav_order: 109
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Brodalumab: predicted new indication Strongyloidiasis (evidence level L5). Approved use: Moderate to severe plaque psoriasis in adult patients who are candida…"
monitor_inn: "Brodalumab"
predicted_indications: ["strongyloidiasis", "eye disease", "vitamin deficiency disorder", "von Hippel anomaly", "optic perineuritis", "isolated optic neuritis", "chronic relapsing inflammatory optic neuropathy", "recurrent idiopathic neuroretinitis", "episcleritis periodica fugax", "nodular episcleritis"]
---

# Brodalumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Brodalumab: From Plaque Psoriasis to Strongyloidiasis
{: .text-alpha }

## One-Sentence Summary

Brodalumab is an IL-17 receptor A (IL-17RA) blocking antibody, originally used to treat moderate to severe plaque psoriasis in adults who are candidates for systemic therapy.
The TxGNN model predicts it may be effective for **strongyloidiasis** with a very high score, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Moderate to severe plaque psoriasis in adult patients who are candidates for systemic therapy |
| Predicted New Indication | Strongyloidiasis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for brodalumab: "Brodalumab is a human monoclonal IgG2 antibody that selectively binds to human IL-17RA and inhibits its interactions with cytokines IL-17A, IL-17F, IL-17C, IL-17A/F heterodimer, and IL-25. IL-17RA is a protein expressed on the cell surface and is a required component of receptor complexes utilized by multiple IL-17 family cytokines." ([DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688), label version 2026-05-28; accessed 2026-11-19.) Based on known pharmacology, brodalumab blocks IL-17RA signaling, which is why it is effective in psoriasis, a disease driven by IL-17-mediated inflammation.

The link to strongyloidiasis is weak. Host defense against helminths such as *Strongyloides* is driven mainly by type 2 immunity (IL-4, IL-5, IL-13), so blocking IL-17 has no obvious therapeutic rationale. The high TxGNN score appears to be a model output without biological support.

For context, the other top-ranked predictions (all also Hold) are mostly eye-related inflammatory conditions, such as optic neuritis variants, episcleritis, and a broad "eye disease" category. Among these:
- Immune-mediated optic and ocular inflammation may involve Th17 cells, giving a theoretical but unproven link.
- The "eye disease" literature does not show therapeutic benefit. It includes a case report of Behçet's disease arising after brodalumab initiation (a possible paradoxical reaction) and a pharmacovigilance analysis of drug-associated uveitis.
- Vitamin deficiency disorder and von Hippel anomaly have no identifiable mechanistic link.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for strongyloidiasis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/003959 | Kyntheum | brodalumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-brodalumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Kyntheum (EMA product number EMEA/H/C/003959), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Kyntheum is indicated for the treatment of moderate to severe plaque psoriasis in adult patients who are candidates for systemic therapy.

Source: [Kyntheum — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/kyntheum-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/003959; product information updated 27/08/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-brodalumab-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals**: Crohn disease, inflammatory bowel disease, and Crohn's colitis. These come from drug-disease edges in the TxGNN knowledge graph, not from label text, and should be verified against the SmPC.
- **Drug Interactions**: 68 interactions were identified. Examples include:
  - **Major**: adalimumab, baricitinib, certolizumab pegol, BCG live vaccine (Tice substrain)
  - **Moderate**: roflumilast, alefacept, alemtuzumab, anakinra, canakinumab, tetanus toxoid, and several live or other vaccines (anthrax, adenovirus, cholera, and others)
  - **Minor**: zinc salts (acetate, gluconate, sulfate, chloride)
- Overall, the combination with other immunosuppressants and with live vaccines deserves particular caution.

Please refer to the SmPC for warnings and formal contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The strongyloidiasis prediction has a high model score but no clinical or literature support and no plausible mechanism, since helminth defense depends on type 2 rather than IL-17 immunity. Blocking IL-17 could even be undesirable in an infectious setting.

<!-- review:begin eu-lic-20261031-brodalumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Blocking IL-17 could even be undesirable in an infectious setting. In addition, the only EU authorization has been cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-brodalumab-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (for example, from DrugBank) and a mechanistic assessment of IL-17RA blockade in helminth infection
- Warnings and contraindications from the SmPC, which are currently missing and block safety screening
- Preclinical or clinical evidence in strongyloidiasis; if none exists, consider prioritizing candidates with better support, such as immune-mediated ocular inflammation, after careful review of the paradoxical-reaction and uveitis signals
- Review of the Crohn disease and inflammatory bowel disease contraindication signal and the immunosuppressant and live-vaccine interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, the only EU authorization has been cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Kyntheum added as a quotation | Added a sourced section | [Kyntheum — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/kyntheum-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

