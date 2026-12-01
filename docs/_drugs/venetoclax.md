---
layout: default
title: Venetoclax
parent: AI Predictions (L5)
nav_order: 663
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
monitor_inn: "Venetoclax"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
description: "Venetoclax: predicted new indication Hodgkins lymphoma (evidence level L5). Approved use: Venclyxto in combination with obinutuzumab is indicated for the treat…"
---

# Venetoclax
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## One-Sentence Summary

Venetoclax is a selective BCL-2 inhibitor, originally authorised in the EU for chronic lymphocytic leukaemia (CLL) and for newly diagnosed acute myeloid leukaemia (AML) in patients ineligible for intensive chemotherapy.
For this top-ranked prediction, the data compiled for this report contain **no registered clinical trials** and **1 publication** (a biological study of the B-cell receptor). Supporting evidence comes mainly from the approved CLL indication, not from studies of this subtype.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Venclyxto in combination with obinutuzumab is indicated for the treatment of adult patients with previously untreated chronic lymphocytic leukaemia (CLL) (see section 5.1). Venclyxto in combination with rituximab is indicated for the treatment of adult patients with CLL who have received at least on |
| Predicted New Indication | Hodgkins lymphoma |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 (as assigned in the compiled data, based on the approved CLL indication; see note below) |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Proceed with Guardrails |

*Note:* No trials are registered specifically for this predicted subtype. The L1 level reflects the strength of evidence in CLL as a whole (for example the Phase 3 MURANO trial), not subtype-specific studies.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for venetoclax: "Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics." ([DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018), label version 2026-05-20; accessed 2026-11-19.) Venetoclax is nonetheless known as a selective, oral BCL-2 inhibitor. CLL cells depend on BCL-2 overexpression to survive, and blocking BCL-2 restores apoptosis.

The predicted indication is not a new disease. "Pregerminal center CLL/SLL" is the unmutated-IGHV subset of CLL, which is typically associated with a poorer prognosis. Venetoclax has already been authorised in the EU for CLL, so this prediction is essentially a refinement of the existing indication. BCL-2 dependence is a general feature of CLL/SLL, and the approved CLL indication therefore applies directly.

<!-- review:begin eu-lic-20261201e-venetoclax-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Venetoclax is already authorised in the EU for CLL," The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-venetoclax-1 -->

The single publication identified (Forconi et al., 2022) is a review of tumour B-cell receptor structure and function in CLL. It explains the biology of the U-CLL and M-CLL subsets but does not test venetoclax.

The same CLL/SLL rationale applies to the second-ranked prediction, CLL/SLL with somatic hypermutation of the immunoglobulin heavy chain variable region (the mutated-IGHV subset).

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for the predicted indication.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35158929](https://pubmed.ncbi.nlm.nih.gov/35158929/) | 2022 | Biological/translational study | Cancers | Reviews how the tumour B-cell receptor shapes CLL biology and clinical behaviour, including the unmutated-IGHV (pre-germinal center, poorer prognosis) and mutated-IGHV (post-germinal center, better prognosis) subsets. It does not directly test venetoclax. |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004106 | Venclyxto | venetoclax | Valid |

<!-- licenses:end -->

---

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (BCL-2 inhibitor) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction screening returned 100 interactions in total. Among the main ones listed, the following are classified as **Major**: aprepitant, dexamethasone, clarithromycin, eliglustat, rolapitant, fidaxomicin, cobicistat, deferiprone and samarium (153Sm) lexidronam. Moderate interactions include alvimopan, loperamide, cimetidine, miconazole, rifaximin and clotrimazole. Several of these (for example clarithromycin and cobicistat) are consistent with strong CYP3A inhibitors affecting venetoclax exposure.

Warnings and contraindications from the product label were not available. Please refer to the SmPC for the full safety information.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The predicted indication is a molecular subset of CLL/SLL, a disease for which venetoclax is already approved and supported by Phase 3 evidence. However, no trials or efficacy studies exist specifically for this subtype.

<!-- review:begin eu-lic-20261106-venetoclax-1 -->

> **Review correction (2026-11-24)**: Originally stated: "However, no trials or efficacy studies exist specifically for this subtype, and the EU authorisation is recorded as cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-venetoclax-1 -->

**To proceed, the following is needed:**
- Safety information from the SmPC (warnings and contraindications), which is currently a blocking gap
- Confirmation of the current EU authorisation status of Venclyxto
- Mechanism of action data from DrugBank
- Subtype-level (IGHV status) efficacy analyses from existing CLL trials
- A drug-interaction management plan, particularly for CYP3A inhibitors and inducers

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "and the EU authorisation is recorded as cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data from DrugBank are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-01 | "Venetoclax is already authorised in the EU for CLL," → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

