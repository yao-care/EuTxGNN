---
layout: default
title: Andexanet Alfa
parent: AI Predictions (L5)
nav_order: 51
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Andexanet Alfa: predicted new indication Glanzmann thrombasthenia (evidence level L5). Approved use: For adult patients treated with a direct factor Xa (FXa) inhibitor (a…"
monitor_inn: "Andexanet alfa"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Andexanet alfa: From FXa Inhibitor Reversal to Glanzmann Thrombasthenia
{: .text-alpha }

## One-Sentence Summary

Andexanet alfa was originally used to reverse the anticoagulant effect of the direct factor Xa inhibitors apixaban and rivaroxaban in adults with life-threatening or uncontrolled bleeding.
The TxGNN model predicts it may be effective for **Glanzmann thrombasthenia**, but **no clinical trials** and **no publications** currently support this direction.
The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | For adult patients treated with a direct factor Xa (FXa) inhibitor (apixaban or rivaroxaban) when reversal of anticoagulation is needed due to life-threatening or uncontrolled bleeding. |
| Predicted New Indication | Glanzmann thrombasthenia |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for andexanet alfa: "Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)." ([DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c), label version 2025-05-23; accessed 2026-11-19.) Based on the available descriptions, andexanet alfa is a recombinant, catalytically inactive factor Xa decoy. It binds and sequesters direct FXa inhibitors, and indirectly affects tissue factor pathway inhibitor (TFPI). Its efficacy is in restoring normal coagulation in patients who are anticoagulated with these drugs.

Glanzmann thrombasthenia is an inherited defect of the platelet integrin alphaIIb-beta3 that causes platelet aggregation failure. Andexanet alfa does not act on platelet function, and patients with this condition are not taking FXa inhibitors. No plausible mechanistic link was identified.

The high TxGNN score (0.9977) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related bleeding disorders, not biological evidence. The prediction should be regarded as a hypothesis-generating signal only.

Other top-ranked predictions have the same weakness. They include primary release disorder of platelets, pseudo-von Willebrand disease, hemophilia, constitutional thrombocytopenia, collagen receptor defects, acquired coagulation factor deficiency, Scott syndrome, congenital prothrombin deficiency and hereditary thrombocytosis with transverse limb defect. Each is also rated L5 with a Hold recommendation.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004108 | Ondexxya | andexanet alfa | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-andexanet_alfa-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Ondexxya (EMA product number EMEA/H/C/004108), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> For adult patients treated with a direct factor Xa (FXa) inhibitor (apixaban or rivaroxaban) when reversal of anticoagulation is needed due to life-threatening or uncontrolled bleeding.

Source: [Ondexxya — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ondexxya-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/004108; product information updated 14/11/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-andexanet_alfa-1 -->

## Safety Considerations

- **Thromboembolic risk**: For the prediction of hereditary thrombocytosis, the compiled rationale notes that andexanet alfa carries a thromboembolic warning. This would also be a theoretical concern in any anticoagulated patient with a bleeding disorder such as hemophilia.

For other safety information, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on model scores. There are no clinical trials or publications for Glanzmann thrombasthenia, and no plausible mechanistic link exists, because andexanet alfa does not affect platelet integrin function.

<!-- review:begin eu-lic-20261031-andexanet_alfa-1 -->

> **Review correction (2026-11-24)**: Originally stated: "There are no clinical trials or publications for Glanzmann thrombasthenia, and no plausible mechanistic link exists, because andexanet alfa does not affect platelet integrin function. The only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-andexanet_alfa-1 -->

**To proceed, the following is needed:**
- Warnings and contraindications from the SmPC, which are currently missing and block safety screening
- Mechanism-of-action data from DrugBank
- Preclinical or mechanistic evidence showing a rational link to platelet aggregation defects
- Clarification of the current regulatory status of Ondexxya in the EU

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The only EU authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Ondexxya added as a quotation | Added a sourced section | [Ondexxya — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/ondexxya-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

