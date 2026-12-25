---
layout: default
title: Azathioprine
parent: AI Predictions (L5)
nav_order: 78
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Azathioprine: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Prophylaxis of transplant rejection (kidney, liver, heart, lung…"
monitor_inn: "Azathioprine"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "WHIM syndrome", "granulomatous disease, chronic, autosomal recessive, 5", "osteoarthritis", "granulomatous disease with defect in neutrophil chemotaxis", "acromesomelic dysplasia, Hunter-Thompson type"]
---

# Azathioprine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Azathioprine: From Transplant Rejection Prophylaxis and Autoimmune Disease to Colobomatous Microphthalmia-Rhizomelic Dysplasia Syndrome
{: .text-alpha }

## One-Sentence Summary

Azathioprine is an immunosuppressant antimetabolite, originally used to prevent organ transplant rejection and to treat several autoimmune and inflammatory diseases.
The TxGNN model predicts it may be effective for **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, a rare developmental disorder.
This prediction rests on the model score alone, with **0 clinical trials** and **0 publications** supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prophylaxis of transplant rejection (kidney, liver, heart, lung, pancreas), plus severe autoimmune and inflammatory diseases such as rheumatoid arthritis, lupus, inflammatory bowel disease, multiple sclerosis and myasthenia gravis |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of azathioprine as: Amidophosphoribosyltransferase inhibitor; DNA inhibitor ([ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542), CC BY-SA 3.0; accessed 2026-11-19.) Azathioprine is a purine antimetabolite immunosuppressant, and its efficacy in transplant rejection and autoimmune disease is established. It is generally understood to suppress lymphocyte proliferation.

The predicted indication, colobomatous microphthalmia-rhizomelic dysplasia syndrome, is a rare congenital developmental disorder of the eye and skeleton. No plausible mechanistic link between purine antimetabolite immunosuppression and this condition has been identified. The very high score (1.0000) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be read as biological or clinical support.

No trials or publications exist for this drug-disease pair, so the prediction is best treated as a hypothesis-generating signal only.

*Context from the same prediction list:* Azathioprine's higher-ranked predictions with real evidence, inflammatory bowel disease and ulcerative colitis, are already labeled uses and therefore are not true repurposing. Several other top predictions (WHIM syndrome, chronic granulomatous disease variants) involve primary immune or phagocyte defects where further immunosuppression would raise infection risk.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/005055 | Jayempi | azathioprine | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-azathioprine-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Jayempi (EMA product number EMEA/H/C/005055), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Transplantation
> Jayempi is indicated in combination with other immunosuppressive agents for the prophylaxis of transplant rejection in patients receiving allogenic kidney, liver, heart, lung or pancreas transplants.

Source: [Jayempi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/jayempi-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005055; product information updated 23/04/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-azathioprine-1 -->

## Safety Considerations

- **Conditions flagged in the knowledge graph as potential contraindications** (drug-disease contraindication links, not label text): pancreatitis, thrombocytopenia, anaemia (including macrocytic anaemia), impaired renal function, infectious disease (including fungal infection and dermatophytosis), lymphoma (including primary central nervous system lymphoma, lymphosarcoma and hepatosplenic T-cell lymphoma), hepatic vein thrombosis and Budd-Chiari syndrome.
- **Drug Interactions** (100 interactions recorded; the main ones available are listed):
  - Moderate: mesalazine, balsalazide, olsalazine, sulfasalazine (aminosalicylates)
  - Minor: zinc acetate, zinc gluconate, zinc sulfate
  - Severity not classified: epinephrine, amphotericin B, acetylsalicylic acid, calcitriol, pantoprazole, omeprazole, glimepiride, metformin, rosiglitazone, doxycycline, clotrimazole, morphine, sucralfate

Please refer to the SmPC for label-level warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone (evidence level L5), with no trials, no literature and no plausible mechanism for a rare congenital developmental disorder. Azathioprine's myelosuppressive and infection risks add to the case against pursuing this indication without supporting data.

**To proceed, the following is needed:**
- Mechanism of action data and a biological rationale linking purine antimetabolite activity to this syndrome's pathology
- Preclinical or case-level evidence of benefit in the condition
- Label-level warnings and contraindications from the SmPC to support a safety screen

<!-- review:begin eu-lic-20261031-azathioprine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Label-level warnings and contraindications from the SmPC to support a safety screen / Confirmation of the product's current regulatory status in the EU, since the only authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-azathioprine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Confirmation of the product's current regulatory status in the EU, since the only authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1542 (azathioprine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1542) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Jayempi added as a quotation | Added a sourced section | [Jayempi — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/jayempi-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

