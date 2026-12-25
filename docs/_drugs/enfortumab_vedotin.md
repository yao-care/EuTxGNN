---
layout: default
title: Enfortumab Vedotin
parent: AI Predictions (L5)
nav_order: 225
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Enfortumab Vedotin: predicted new indication Leprosy (evidence level L5). Approved use: Padcev, in combination with pembrolizumab…"
monitor_inn: "Enfortumab vedotin"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "malignant catarrh", "infectious bovine rhinotracheitis"]
---

# Enfortumab Vedotin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Enfortumab Vedotin: From Urothelial Cancer to Leprosy
{: .text-alpha }

## One-Sentence Summary

Enfortumab vedotin is an antibody-drug conjugate (ADC) originally used to treat unresectable, locally advanced or metastatic urothelial cancer.
The TxGNN model's top-ranked prediction is **leprosy**, but there are **0 clinical trials** and **0 publications** supporting it, so this is a model prediction only.
The only prediction in the list with a registered clinical trial is HER2-positive breast carcinoma (rank 10, 1 Phase 2 trial), and its evidence is still indirect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Padcev, in combination with pembrolizumab, is indicated for first-line treatment of adult patients with unresectable or metastatic urothelial cancer who are eligible for platinum-containing chemotherapy. As monotherapy, it is indicated for adults with locally advanced or metastatic urothelial cancer who have previously received platinum-containing chemotherapy and a PD-1 or PD-L1 inhibitor. |
| Predicted New Indication | Leprosy (top-ranked prediction) |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enfortumab vedotin: "Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker." ([DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed), label version 2026-08-04; accessed 2026-11-19.) Based on known information, enfortumab vedotin is an ADC that targets Nectin-4 and delivers the cytotoxic payload MMAE to tumour cells. Its efficacy in urothelial cancer is established, but that does not carry over to leprosy.

For leprosy, no mechanistic rationale was identified. Leprosy is a bacterial infection caused by *Mycobacterium leprae*, and there is no known link between Nectin-4-directed cytotoxicity and its pathology. The high TxGNN score (0.9953) should be read as a model output only. It has no supporting clinical or literature evidence.

The other top-ranked predictions are similarly weak. Multiple endocrine neoplasia, cerebral infarction, HIV infection, homozygous familial hypercholesterolemia, cytomegalovirus infection and candidiasis have no plausible therapeutic rationale. The cytomegalovirus and candidiasis literature consists of adverse-event reports (a case report of severe ulcerative esophagitis, and a pharmacovigilance study), not evidence of benefit. Infectious bovine rhinotracheitis and malignant catarrh are veterinary diseases, and their identical scores suggest a TxGNN model (deep learning) artifact.

---

## Clinical Trial Evidence

There are no clinical trials for the top-ranked prediction (leprosy). The only registered trial among the listed predictions relates to HER2-positive breast carcinoma (rank 10):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04225117](https://clinicaltrials.gov/study/NCT04225117) | Phase 2 | Active, not recruiting | 329 | EV-202: multicohort study of enfortumab vedotin in locally advanced or metastatic solid tumours (cohort 9 adds pembrolizumab). Primary endpoint is confirmed objective response rate. It is unconfirmed whether a breast cohort is included, and no results are provided. |

---

## Literature Evidence

There is currently no related literature for leprosy. The literature below was retrieved for other predictions and offers only indirect context:

<!-- review:begin eu-lic-20261106-enfortumab_vedotin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "This authorization is listed as cancelled in the data compiled for this report." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-enfortumab_vedotin-1 -->

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42647281](https://pubmed.ncbi.nlm.nih.gov/42647281/) | 2026 | Case report | Reports (MDPI) | Severe diffuse ulcerative esophagitis after enfortumab vedotin plus pembrolizumab in metastatic urothelial carcinoma (a safety report, relevant to the cytomegalovirus prediction) |
| [41341429](https://pubmed.ncbi.nlm.nih.gov/41341429/) | 2025 | Pharmacovigilance (FAERS) | Clinical Epidemiology | Real-world risk signals of ADCs in bladder cancer (a safety study, relevant to the candidiasis prediction) |
| [41654096](https://pubmed.ncbi.nlm.nih.gov/41654096/) | 2026 | Review | Critical Reviews in Oncology/Hematology | Narrative synthesis of real-world evidence for 10 recently approved oncology drugs |
| [42480966](https://pubmed.ncbi.nlm.nih.gov/42480966/) | 2026 | Review | Cancer Letters | ADCs against multidrug-resistant cancers: biomarker-guided selection, payloads, linkers, bystander effects |
| [41384708](https://pubmed.ncbi.nlm.nih.gov/41384708/) | 2026 | Review | Histopathology | Molecular pathology of bladder cancer |
| [32315240](https://pubmed.ncbi.nlm.nih.gov/32315240/) | 2020 | Review | American Society of Clinical Oncology Educational Book | Resurgence of ADCs in cancer therapeutics: novel targets and payloads |
| [40614854](https://pubmed.ncbi.nlm.nih.gov/40614854/) | 2025 | Preclinical | Cancer Letters | Polyploid giant cancer cells mediate resistance to HER2-targeting ADCs |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005392 | Padcev | Enfortumab vedotin | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-enfortumab_vedotin-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Padcev (EMA product number EMEA/H/C/005392), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Muscle invasive bladder cancer (MIBC)
> Padcev, in combination with pembrolizumab, as neoadjuvant treatment and then continued after radical cystectomy as adjuvant treatment, is indicated for the treatment of adult patients with resectable muscle invasive bladder cancer (MIBC).

Source: [Padcev — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/padcev-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005392; product information updated 16/11/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-enfortumab_vedotin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy: ADC (Nectin-4-directed antibody with MMAE cytotoxic payload) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions (typically haematological parameters, liver and renal function, and blood glucose) |
| Handling Protection | Because the payload is a cytotoxic agent, follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the DDI query. Those shown are mainly Moderate-level interactions with antidiabetic agents, including acarbose, metformin, pioglitazone, glimepiride, glipizide, glyburide, and the DPP-4 inhibitors, SGLT2 inhibitors and GLP-1 agonists (e.g. alogliptin, linagliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, dulaglutide, exenatide). Aprepitant is also listed at Moderate level. The one **Major** interaction shown is **clarithromycin**.
- **Adverse-event signals in the literature**: A case report describes severe ulcerative esophagitis with enfortumab vedotin plus pembrolizumab, and a FAERS study describes real-world risk signals for ADCs in bladder cancer.

For warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The leprosy prediction rests only on a model score of 0.9953, with no clinical trials, no literature and no plausible mechanistic link. The same applies to the other top-ranked predictions. HER2-positive breast carcinoma is the only one with a plausible rationale and a registered trial, but that evidence is indirect and rated L4.

<!-- review:begin eu-lic-20261106-enfortumab_vedotin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The leprosy prediction rests only on a model score of 0.9953, with no clinical trials, no literature and no plausible mechanistic link. The Padcev EU marketing authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-enfortumab_vedotin-2 -->

**To proceed, the following is needed:**
- Confirmation of whether NCT04225117 includes a breast cancer cohort, and its results if available
- Nectin-4 expression data in the proposed target tissue (for example HER2-positive and triple-negative breast cancer)
- Detailed mechanism of action data
- SmPC warnings and contraindications
- A safety review of the Major clarithromycin interaction and the many antidiabetic interactions before any new use is considered

<!-- review:begin eu-lic-20261106-enfortumab_vedotin-3 -->

> **Review correction (2026-11-24)**: Originally stated: "SmPC warnings and contraindications, and clarification of the reasons for and implications of the cancelled EU authorization" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-enfortumab_vedotin-3 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "This authorization is listed as cancelled in the data compiled for this report" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The Padcev EU marketing authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and clarification of the reasons for and implications of the cancelled EU authorization" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Padcev added as a quotation | Added a sourced section | [Padcev — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/padcev-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

