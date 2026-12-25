---
layout: default
title: Fulvestrant
parent: AI Predictions (L5)
nav_order: 275
evidence_level: L5
indication_count: 10
monitor_inn: "Fulvestrant"
predicted_indications: ["HIV infectious disease", "multiple endocrine neoplasia", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "rheumatoid arthritis", "acne (disease)", "brachydactyly-syndactyly syndrome", "hemoglobinopathy", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-25
description: "Fulvestrant: predicted new indication HIV infectious disease (evidence level L5). Approved use: Fulvestrant is indicated for the treatment of estrogen receptor posit…"
---

# Fulvestrant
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

## Fulvestrant: Estrogen receptor antagonist and degrader → HIV infectious disease (HIV infectious disease)
{: .text-alpha }

## One-Sentence Summary

Fulvestrant is an estrogen receptor antagonist and degrader used in hormone receptor-positive breast cancer.
The TxGNN model predicts it may be effective for **HIV infectious disease**, but there are currently **no clinical trials** and only **2 publications** with loose or indirect links to this direction (one preclinical in vitro study and one on a different retroviral disease).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Fulvestrant is indicated for the treatment of estrogen receptor positive, locally advanced or metastatic breast cancer in postmenopausal women:  not previously treated with endocrine therapy, or with disease relapse on or after adjuvant anti-estrogen therapy, or disease progression on antiestrogen t |
| Predicted New Indication | HIV infectious disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fulvestrant: "Many breast cancers have estrogen receptors (ER) and the growth of these tumors can be stimulated by estrogen. Fulvestrant is an estrogen receptor antagonist that binds to the estrogen receptor in a competitive manner with affinity comparable to that of estradiol and downregulates the ER protein in human breast cancer cells." ([DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a), label version 2026-10-16; accessed 2026-11-19.) Based on general pharmacology, fulvestrant acts on the estrogen receptor (ER) as an antagonist and degrader.

A 2026 in vitro study (JCI Insight) examined how estrogen, ER ligands (including fulvestrant) and HIV latency-reversing agents affect estrogen receptor α in CD4+ T cells. This suggests the ER pathway may influence HIV transcription and latency, which offers a plausible but unproven link. The second publication concerns HTLV-1-associated myelopathy, a different retroviral disease, and does not study HIV directly.

No human data exist for HIV. The high score is a computational prediction only, and the direction and size of any effect in patients are unknown.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42430506](https://pubmed.ncbi.nlm.nih.gov/42430506/) | 2026 | Preclinical in vitro study | JCI Insight | Evaluated the effect of estrogen, fulvestrant and HIV latency-reversing agents on ERα nuclear translocation and signaling in CD4+ T cells |
| [40343334](https://pubmed.ncbi.nlm.nih.gov/40343334/) | 2025 | Cohort (multi-omics) | Research Square | Multi-cohort analysis of HTLV-1-associated myelopathy, a different retroviral disease; not an HIV study |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000540 | Faslodex | fulvestrant | Valid |
| EMEA/H/C/004649 | Fulvestrant Mylan | fulvestrant | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-fulvestrant-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Faslodex (EMA product number EMEA/H/C/000540), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Faslodex is indicated:
> • as monotherapy for the treatment of estrogen receptor positive, locally advanced or metastatic breast cancer in postmenopausal women:
> - not previously treated with endocrine therapy, or
> - with disease relapse on or after adjuvant antiestrogen therapy, or disease progression on antiestrogen therapy.
> • in combination with palbociclib for the treatment of hormone receptor (HR)-positive, human epidermal growth factor receptor 2 (HER2)-negative locally advanced or metastatic breast cancer in women who have received prior endocrine therapy (see section 5.1).

Source: [Faslodex — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/faslodex-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000540; product information updated 15/05/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-fulvestrant-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Endocrine therapy (selective estrogen receptor degrader), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

## Safety Considerations

- **Drug Interactions**: 92 potential interactions were identified, all with an unspecified severity level. Examples include warfarin, metformin, simvastatin, dexamethasone, prednisone, morphine, bupropion, and several proton pump inhibitors (omeprazole, pantoprazole, lansoprazole) and H2 blockers (famotidine, ranitidine). Their clinical significance needs checking against the SmPC.

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only direct support is one preclinical in vitro study of ER signaling in CD4+ T cells. No clinical trial or study in people with HIV exists, so the evidence level is L5. The high TxGNN score alone does not justify moving forward.

**To proceed, the following is needed:**
- Mechanistic data on fulvestrant's effect on HIV latency and transcription, in vitro and in animal models
- Evidence on whether ER antagonism helps or harms in HIV, including immune effects
- Detailed mechanism of action data and SmPC safety information (warnings, contraindications)
- A safety assessment for people living with HIV, including interactions with antiretroviral therapy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cligavyx (fulvestrant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e20d8ca3-8837-4003-8b01-1ebec342062a) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Faslodex added as a quotation | Added a sourced section | [Faslodex — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/faslodex-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

