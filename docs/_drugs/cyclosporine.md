---
layout: default
title: Cyclosporine
parent: Medium Evidence (L3-L4)
nav_order: 162
evidence_level: L4
indication_count: 7
last_modified_at: 2026-12-25
description: "Cyclosporine: predicted new indication Granulomatous disease, chronic, autosomal recessive (evidence level L4). Approved use: Treatment of moderate to severe dry eye disease (keratoconjunctivitis…"
monitor_inn: "cyclosporine"
predicted_indications: ["granulomatous disease, chronic, autosomal recessive", "brain aneurysm", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "congenital ichthyosiform erythroderma", "fetal erythroblastosis", "brachydactyly-syndactyly syndrome", "prolapse of lacrimal gland"]
---

# Cyclosporine
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **7** 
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

## Cyclosporine: From Dry Eye Disease to granulomatous disease, chronic, autosomal recessive
{: .text-alpha }

## One-Sentence Summary

Cyclosporine is a calcineurin inhibitor, which has been authorized in the EU as an ophthalmic product (current status: see the Quick Overview and the table under EU Market Information) for dry eye disease and vernal keratoconjunctivitis.
The TxGNN model predicts it may be effective for **autosomal recessive chronic granulomatous disease (CGD)**, but there are currently **0 clinical trials** and only **1 publication**, which is indirect evidence.

<!-- review:begin eu-lic-20261201e-cyclosporine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "authorized in the EU as an ophthalmic product for" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-cyclosporine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of moderate to severe dry eye disease (keratoconjunctivitis sicca) in adult patients, which has not improved despite treatment with tear substitutes |
| Predicted New Indication | Granulomatous disease, chronic, autosomal recessive |
| TxGNN Prediction Score | 0.9968 |
| Evidence Level | L4 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cyclosporine: "Cyclosporine is a potent immunosuppressive agent that in animals prolongs survival of allogeneic transplants involving skin, kidney, liver, heart, pancreas, bone marrow, small intestine, and lung. Cyclosporine has been demonstrated to suppress some humoral immunity and to a greater extent, cell-mediated immune reactions such as allograft rejection, delayed hypersensitivity, experimental allergic encephalomyelitis, Freund’s adjuvant arthritis, and graft versus host disease in many animal species for a variety of organs." ([DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f), label version 2026-09-10; accessed 2026-11-19.) Based on known information, cyclosporine is a calcineurin inhibitor that suppresses T-cell activation. Its efficacy in inflammatory eye disease (dry eye disease, vernal keratoconjunctivitis) is established, and mechanistically it might be applicable to immune-dysregulation conditions.

The link to CGD is weak. The only retrieved publication is a 2012 cohort study on stem cell transplantation for CGD. In transplantation, calcineurin inhibitors are typically used for graft-versus-host disease prophylaxis. This does not show that cyclosporine treats CGD itself. The high TxGNN score most likely reflects network proximity to immune and inflammatory pathways rather than demonstrated efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22078471](https://pubmed.ncbi.nlm.nih.gov/22078471/) | 2012 | Cohort | J Allergy Clin Immunol | Survival after sibling or unrelated donor stem cell transplantation in CGD was excellent. This is indirect evidence, as it does not evaluate cyclosporine as a treatment for CGD. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002066 | Ikervis | ciclosporin | Valid |
| EMEA/H/C/004411 | Verkazia | ciclosporin | Valid |
| EMEA/H/C/006250 | Vevizye | ciclosporin | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-cyclosporine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three authorizations are currently valid." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-cyclosporine-1 -->

---

<!-- review:begin eu-lsmpc-20261225-cyclosporine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ikervis (EMA product number EMEA/H/C/002066), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Treatment of severe keratitis in adult patients with dry eye disease, which has not improved despite treatment with tear substitutes (see section 5.1).

Source: [Ikervis — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ikervis-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002066; product information updated 23/06/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-cyclosporine-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** The drug-disease contraindication links in the TxGNN knowledge graph include hypertension, kidney disease, liver disease, epilepsy, infectious diseases (including eye infections and conjunctivitis), hyperbilirubinemia (including Gilbert syndrome), hypertriglyceridemia, thrombocytopenic purpura, intracranial hypertension (pseudotumor cerebri), and cancers (including lymphoma and primary CNS lymphoma). These need to be checked against the SmPC.
- **Drug Interactions:** 823 interactions were recorded. Examples include:
  - **Major:** Loperamide
  - **Moderate:** Rabeprazole, hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide, amphotericin B, bupropion, aprepitant, mesalazine, acetylsalicylic acid, metronidazole
  - **Minor:** Ranitidine, doxycycline

Please refer to the SmPC for the full label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone. There are no clinical trials, and the single publication concerns stem cell transplantation, not cyclosporine treatment. The label safety data is unavailable.

<!-- review:begin eu-lic-20261106-cyclosporine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The EU authorizations are all cancelled, and the label safety data is unavailable." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cyclosporine-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (MOA) to enable a mechanistic analysis
- Label warnings and contraindications from the EU product information
- Direct preclinical or clinical evidence of cyclosporine in CGD
- Assessment of route and formulation compatibility, since existing EU products are ophthalmic and CGD would likely need systemic exposure

<!-- review:begin eu-lic-20261106-cyclosporine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Assessment of route and formulation compatibility, since existing EU products are ophthalmic and CGD would likely need systemic exposure / Clarification of why the EU authorizations were cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-cyclosporine-2 -->

---

**Other predicted indications (all on hold):**

| Predicted Indication | TxGNN Score | Evidence Level | Note |
|------|------|------|------|
| Brain aneurysm | 0.9950 | L5 | Only small 1990s studies on vasospasm after subarachnoid hemorrhage, a complication of rupture rather than aneurysm treatment. A 2017 animal study found T cells are dispensable for aneurysm formation. |
| Colobomatous microphthalmia-rhizomelic dysplasia syndrome | 0.9939 | L5 | Prediction only |
| Congenital ichthyosiform erythroderma | 0.9938 | L5 | Prediction only; speculative link to skin inflammation |
| Fetal erythroblastosis | 0.9937 | L5 | Only an in vitro bilirubin transport study |
| Brachydactyly-syndactyly syndrome | 0.9931 | L5 | Prediction only |
| Prolapse of lacrimal gland | 0.9908 | L5 | Prediction only; structural problem with loose proximity to approved eye indications |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "he EU authorizations are all cancelled, and t" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "Clarification of why the EU authorizations were cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyclosporine, Modfied (cyclosporine) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5baaf78c-90f6-abcf-52c8-814490f3cf9f) |
| 2026-12-01 | “All three authorizations are currently valid” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "authorized in the EU as an ophthalmic product for" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ikervis added as a quotation | Added a sourced section | [Ikervis — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ikervis-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

