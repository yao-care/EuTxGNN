---
layout: default
title: Natalizumab
parent: AI Predictions (L5)
nav_order: 421
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Natalizumab: predicted new indication Bronchitis (evidence level L5). Approved use: Highly active relapsing remitting multiple sclerosis (RRMS) in adults…"
monitor_inn: "Natalizumab"
predicted_indications: ["bronchitis", "parapsoriasis", "psoriasis", "severe nonproliferative diabetic retinopathy", "acute lichenoid pityriasis"]
---

# Natalizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Natalizumab: From Relapsing Remitting Multiple Sclerosis to Bronchitis
{: .text-alpha }

## One-Sentence Summary

Natalizumab is a monoclonal antibody originally used to treat highly active relapsing remitting multiple sclerosis (RRMS).
The TxGNN model predicts it may be effective for **bronchitis**, but **no clinical trials** and **no publications** currently support this prediction.
The prediction is computational only and is not backed by actual studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Highly active relapsing remitting multiple sclerosis (RRMS) in adults, as a single disease modifying therapy |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for natalizumab: "Natalizumab binds to the α4-subunit of α4β1 and α4β7 integrins expressed on the surface of all leukocytes except neutrophils, and inhibits the α4-mediated adhesion of leukocytes to their counter-receptor(s). The receptors for the α4 family of integrins include vascular cell adhesion molecule-1 (VCAM-1), which is expressed on activated vascular endothelium, and mucosal addressin cell adhesion molecule-1 (MAdCAM-1) present on vascular endothelial cells of the gastrointestinal tract." ([DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962), label version 2026-10-09; accessed 2026-11-19.) Based on known pharmacology, natalizumab blocks alpha4-integrin and limits the trafficking of leukocytes into tissues. This is how it reduces inflammatory activity in multiple sclerosis.

Because excessive leukocyte infiltration is also a feature of airway inflammation, a conceptual link to bronchitis can be drawn. However, natalizumab also causes immunosuppression and raises infection risk, including progressive multifocal leukoencephalopathy (PML). That works against its use in an infectious or inflammatory airway condition. No trials or publications connect natalizumab to bronchitis, so the high model score is not supported by evidence.

## Other Predicted Indications Reviewed

The data also covered nine other predictions. None has supportive clinical trial evidence, and several literature signals point to harm rather than benefit.

| Rank | Predicted Indication | Score | Evidence Level | Main Observation |
|------|------|------|------|------|
| 2 | Parapsoriasis | 0.9937 | L5 | Single case report describing an adverse skin reaction, not a benefit |
| 3 | Psoriasis | 0.9919 | L4 | Conflicting evidence: one case series of 18 MS patients reported improvement, while several case reports describe induced or aggravated psoriasis |
| 4 | Severe nonproliferative diabetic retinopathy | 0.9918 | L5 | Computational prediction only |
| 5 | Acute lichenoid pityriasis | 0.9904 | L5 | Same single adverse-event case report |

All ten predictions were rated Hold.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for bronchitis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000603 | Tysabri | natalizumab | Valid |
| EMEA/H/C/005752 | Tyruko | natalizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-natalizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Tyruko (EMA product number EMEA/H/C/005752), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Tyruko is indicated as single disease modifying therapy in adults with highly active relapsing remitting multiple sclerosis (RRMS) for the following patient groups:
> • Patients with highly active disease despite a full and adequate course of treatment with at least one disease modifying therapy (DMT) (for exceptions and information about washout periods see sections 4.4 and 5.1) or
> • Patients with rapidly evolving severe RRMS defined by 2 or more disabling relapses in one year, and with 1 or more Gadolinium enhancing lesions on brain Magnetic Resonance Imaging (MRI) or a significant increase in T2 lesion load as compared to a previous recent MRI.

Source: [Tyruko — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tyruko-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005752; product information updated 25/09/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-natalizumab-1 -->

## Safety Considerations

- **Contraindications (knowledge graph)**: The knowledge graph lists progressive multifocal leukoencephalopathy (PML) as a disease contraindicated with natalizumab. The literature reviewed documents natalizumab-associated PML, a rare and often fatal brain infection caused by JC virus.
- **Drug Interactions**: 100 interactions were found. Major interactions include corticosteroids (hydrocortisone, prednisolone, prednisone, dexamethasone, betamethasone, budesonide, triamcinolone), radiopharmaceutical or antibody agents (iobenguane I-131, ibritumomab tiuxetan, tositumomab), and levamisole, trimetrexate and mercaptopurine. Moderate interactions include naltrexone, and minor interactions include zinc salts.
- **Cutaneous and hypersensitivity reactions**: The literature describes delayed allergic reactions, a type III systemic reaction, drug eruptions and a sarcoidosis-like reaction.

Please refer to the SmPC for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The bronchitis prediction rests on a high model score alone, with no trials or publications. Natalizumab's immunosuppressive profile and PML risk argue against use in an infection-prone airway condition.

<!-- review:begin eu-lic-20261106-natalizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Natalizumab's immunosuppressive profile and PML risk argue against use in an infection-prone airway condition. Both EU authorizations are cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-natalizumab-1 -->

**To proceed, the following is needed:**
- Mechanism of action data and a clear mechanistic rationale for airway disease
- Preclinical or observational evidence of benefit in bronchitis
- Full safety information from the SmPC, including a PML risk assessment
- Confirmation of the current availability of natalizumab products in the EU
- Reassessment of other candidates, such as psoriasis, only if prospective evidence resolves the conflicting case reports

<!-- review:begin eu-lic-20261106-natalizumab-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Confirmation of the reasons for the authorization cancellations and the current availability of natalizumab products in the EU" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-natalizumab-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Both EU authorizations are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "the reasons for the authorization cancellations and" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tysabri (natalizumab) prescribing information, Biogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c5fdde91-1989-4dd2-9129-4f3323ea2962) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Tyruko added as a quotation | Added a sourced section | [Tyruko — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/tyruko-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

