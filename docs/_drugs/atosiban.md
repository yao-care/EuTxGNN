---
layout: default
title: Atosiban
parent: AI Predictions (L5)
nav_order: 68
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Atosiban: predicted new indication Primary hereditary glaucoma (evidence level L5). Approved use: Delay of imminent pre-term birth in pregnant adult women (regular ute…"
monitor_inn: "Atosiban"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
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

## Atosiban: From Preterm Birth Delay to Primary Hereditary Glaucoma
{: .text-alpha }

## One-Sentence Summary

Atosiban is an oxytocin/vasopressin receptor antagonist, originally used as a tocolytic to delay imminent pre-term birth in pregnant women.
The TxGNN model predicts it may be effective for **primary hereditary glaucoma**, but there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Delay of imminent pre-term birth in pregnant adult women (regular uterine contractions, cervical dilation 1–3 cm, gestational age 24–33 completed weeks, normal foetal heart rate) |
| Predicted New Indication | Primary hereditary glaucoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of atosiban as: Oxytocin receptor antagonist ([ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301), CC BY-SA 3.0; accessed 2026-11-19.) Pharmacology data show that atosiban is a peptide that binds the oxytocin receptor (OXTR) and the vasopressin V1A, V1B and V2 receptors. It is used as a tocolytic, meaning it relaxes the uterus by blocking oxytocin signalling.

The original indication (preterm labour) and the predicted indication (hereditary glaucoma) are unrelated clinically. A link to intraocular pressure regulation or trabecular meshwork function is speculative and not supported by the data compiled here. The very high score (0.9992) reflects a model-derived association, not demonstrated biology, and should be treated as a hypothesis only.

Other high-ranking predictions for this drug include open-angle glaucoma and several hair disorders (alopecia, hypotrichosis). They show similar patterns. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only prediction with any literature is vascular disease (rank 6). That literature is mostly preclinical work on oxytocin-mediated cardioprotection in rats and is not specific to atosiban as a therapy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000253 | Tractocile | atosiban (as acetate) | Valid |
| EMEA/H/C/002329 | Atosiban SUN | atosiban (as acetate) | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-atosiban-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Atosiban SUN (EMA product number EMEA/H/C/002329), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Atosiban is indicated to delay imminent pre-term birth in pregnant adult women with:
> - regular uterine contractions of at least 30 seconds duration at a rate of ≥ 4 per 30 minutes
> - a cervical dilation of 1 to 3 cm (0-3 for nulliparas) and effacement of ≥ 50%
> - a gestational age from 24 until 33 completed weeks
> - a normal foetal heart rate

Source: [Atosiban SUN — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atosiban-sun-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002329; product information updated 20/06/2024; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-atosiban-1 -->

## Safety Considerations

- **Pharmacological targets**: Atosiban acts on the oxytocin receptor and the vasopressin V1A, V1B and V2 receptors. Any new use would need to account for effects on these pathways.
- **Related literature signal**: One cohort study (PMID 30646165) reported an association between tocolytic exposure and intraventricular haemorrhage and death in preterm infants. This is a safety signal, not evidence of benefit.
- **Route and dosing**: Atosiban is a peptide with a short half-life and an IV-only route, which would be a practical barrier for chronic indications such as ocular or dermatologic conditions.

Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (L5), with no clinical trials, no literature and no mechanistic link to glaucoma. Moreover, the IV-only peptide formulation is poorly suited to a chronic eye disease.

<!-- review:begin eu-lic-20261112-atosiban-1 -->

> **Review correction (2026-11-12)**: Originally stated: "The product is also no longer authorized in the EU, and the IV-only" Removed: according to EMA's centrally authorised medicines data (2026-11-06), both atosiban products (Tractocile, EMEA/H/C/000253, and Atosiban SUN, EMEA/H/C/002329) are authorised. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261112-atosiban-1 -->

**To proceed, the following is needed:**
- Detailed mechanism of action data, and preclinical evidence of oxytocin/vasopressin receptor involvement in intraocular pressure or trabecular meshwork function
- SmPC warnings and contraindications for a safety screen
- A feasible route of administration for the eye, such as a local formulation
- Review of whether the same similarity learned by the TxGNN model (deep learning) between related diseases is driving the glaucoma and hair-disorder predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-12 | Removed: "The product is also no longer authorized in the EU" | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL382301 (atosiban): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL382301) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Atosiban SUN added as a quotation | Added a sourced section | [Atosiban SUN — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/atosiban-sun-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

