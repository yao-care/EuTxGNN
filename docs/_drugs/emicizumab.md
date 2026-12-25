---
layout: default
title: Emicizumab
parent: AI Predictions (L5)
nav_order: 220
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Emicizumab: predicted new indication Pseudo-von Willebrand disease (evidence level L5). Approved use: Routine prophylaxis of bleeding episodes in patients with haemophilia…"
monitor_inn: "Emicizumab"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "thrombotic thrombocytopenic purpura", "fetal and neonatal alloimmune thrombocytopenia", "flood factor deficiency"]
---

# Emicizumab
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

## Emicizumab: From Haemophilia A to Pseudo-von Willebrand Disease
{: .text-alpha }

## One-Sentence Summary

Emicizumab (Hemlibra) is a bispecific antibody originally used for routine prevention of bleeding in patients with haemophilia A.
The TxGNN model (deep learning) predicts it may be effective for **pseudo-von Willebrand disease** (score 0.9999). This score comes from the TxGNN model and may reflect similarities the model learned between related diseases, not biological evidence. There are **0 clinical trials** and **0 publications** supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Routine prophylaxis of bleeding episodes in patients with haemophilia A (congenital factor VIII deficiency), with or without factor VIII inhibitors |
| Predicted New Indication | Pseudo-von Willebrand disease |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Emicizumab is a bispecific antibody that bridges activated factor IX and factor X. In this way it mimics the cofactor function of factor VIII in the coagulation cascade. Its original use is preventing bleeds in haemophilia A, where factor VIII is missing or neutralised. The data compiled for this report did not include a formal mechanism-of-action entry. This description comes from the pharmacology and mechanistic annotations available.

Pseudo-von Willebrand disease is a platelet-type disorder. A gain-of-function change in the platelet receptor GP1BA increases platelet binding to von Willebrand factor. The defect is in primary haemostasis, the platelet-based first step of clotting, and not in factor VIII cofactor activity. This means the mechanistic rationale for emicizumab is **weak**. The very high TxGNN score reflects a network-based association and should not be read as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004406 | Hemlibra | emicizumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-emicizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "This drug is marketed in this country, with 1 valid licence out of 1." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-emicizumab-1 -->

<!-- review:begin eu-lsmpc-20261225-emicizumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Hemlibra (EMA product number EMEA/H/C/004406), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Hemlibra is indicated for routine prophylaxis of bleeding episodes in patients with haemophilia A (congenital factor VIII deficiency):
> ● with factor VIII inhibitors

Source: [Hemlibra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/hemlibra-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004406; product information updated 27/10/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-emicizumab-1 -->

## Safety Considerations

- **Drug Interactions** (5 interaction records were found; the three below carry a severity rating):
  - **Anti-inhibitor coagulant complex (aPCC): Major.** Combining it with emicizumab is associated with a risk of thrombotic events and thrombotic microangiopathy.
  - Antihemophilic factor, human recombinant: Moderate.
  - Coagulation factor VIIa, recombinant human: Moderate.
- **Additional concern for this prediction**: Emicizumab is a procoagulant. Thrombotic microangiopathy is a known risk, so any use in thrombosis-prone conditions needs particular caution.

For warnings and contraindications, please refer to the SmPC.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for pseudo-von Willebrand disease has no clinical trials or publications behind it, and the mechanism does not fit: the disease is a platelet defect, not a factor VIII deficiency. It should not advance on the strength of the model score alone.

Among the other candidates predicted for emicizumab, **acquired coagulation factor deficiency** (mainly acquired haemophilia A) is the only one with substantial supporting evidence.
- It has L1-level evidence, including prospective phase 2 (GTH-AHA-EMI) and phase 3 (AGEHA) studies and consensus recommendations.
- It would merit a separate evaluation under "Proceed with Guardrails".
- The guardrails would be thrombosis and thrombotic microangiopathy monitoring, caution with bypassing agents, and specialist-led immunosuppression decisions.

**To proceed, the following is needed:**
- A mechanistic or preclinical study showing that emicizumab-mediated tenase activity could plausibly benefit pseudo-von Willebrand disease.
- Any case reports or clinical data in platelet-type disorders.
- Safety information from the SmPC, covering warnings and contraindications.
- A separate evaluation of the acquired coagulation factor deficiency indication, if the goal is a candidate with real evidence.

<!-- review:begin eu-lic-20261106-emicizumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Safety information from the SmPC, covering warnings and contraindications. / Clarification of the cancelled EU authorization status." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-emicizumab-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the cancelled EU authorization status" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | “marketed, 1 valid licence out of 1” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Hemlibra added as a quotation | Added a sourced section | [Hemlibra — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/hemlibra-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

