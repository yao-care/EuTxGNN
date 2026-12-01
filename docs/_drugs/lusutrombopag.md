---
layout: default
title: Lusutrombopag
parent: AI Predictions (L5)
nav_order: 382
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
description: "Lusutrombopag: predicted new indication Hereditary thrombocytopenia with normal platelets (evidence level L5). Approved use: Severe thrombocytopenia in adult patients with chronic liver disease…"
monitor_inn: "Lusutrombopag"
predicted_indications: ["hereditary thrombocytopenia with normal platelets", "marcothrombocytopenia with mitral valve insufficiency", "transient neonatal thrombocytopenia", "dense granule disease", "platelet storage pool deficiency", "amyotrophic lateral sclerosis", "lower motor neuron syndrome with late-adult onset", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia"]
---

# Lusutrombopag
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

## Lusutrombopag: From Severe Thrombocytopenia in Chronic Liver Disease to Hereditary Thrombocytopenia with Normal Platelets
{: .text-alpha }

## One-Sentence Summary

Lusutrombopag was originally used to treat severe thrombocytopenia in adults with chronic liver disease who are undergoing invasive procedures.
The TxGNN model predicts it may be effective for **hereditary thrombocytopenia with normal platelets**,
but at present there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Severe thrombocytopenia in adult patients with chronic liver disease undergoing invasive procedures |
| Predicted New Indication | Hereditary thrombocytopenia with normal platelets |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | No valid EMA central authorisation (withdrawn, lapsed or expired: 1 of 1) – national authorisations in EU member states are not included in this data |
| Number of Authorizations | 1 (valid: 0) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lusutrombopag: "Lusutrombopag is an orally bioavailable, small molecule TPO receptor agonist that interacts with the transmembrane domain of human TPO receptors expressed on megakaryocytes to induce the proliferation and differentiation of megakaryocytic progenitor cells from hematopoietic stem cells and megakaryocyte maturation." ([DailyMed: Mulpleta (lusutrombopag) prescribing information, VANCOCIN ITALIA SRL](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a390aec3-6e77-45f8-95d3-d4b8c2eeee40), label version 2025-12-09; accessed 2026-11-19.) Lusutrombopag is, however, generally characterized as a thrombopoietin (TPO) receptor agonist. It stimulates megakaryocyte proliferation and differentiation, which raises platelet counts. Its efficacy in thrombocytopenia associated with chronic liver disease is the basis of its original approval.

Inherited thrombocytopenias with a quantitative platelet deficit share the same basic problem as the original indication: too few platelets. In theory, TPO receptor agonism could increase platelet production in patients who retain some megakaryocyte activity.

This link is still speculative. The prediction rests only on a TxGNN model (deep learning) score. The genetic cause of the condition and the degree of residual megakaryopoiesis are unspecified, and there are no trials or publications to support it.

Other high-scoring predictions are weaker still:
- **Macrothrombocytopenia with mitral valve insufficiency** and **transient neonatal thrombocytopenia**: the mechanism is plausible for a low platelet count, but the first often involves platelet formation defects that TPO stimulation may not correct, and the second is self-limiting with no safety data in neonates.
- **Dense granule disease** and **platelet storage pool deficiency**: these are mainly platelet function disorders, so raising platelet number would not directly correct the defect.
- **Lower motor neuron syndrome, polymicrogyria and axial spondylometaphyseal dysplasia**: no plausible mechanistic link was identified. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/004720 | Mulpleo | Lusutrombopag | Withdrawn |

<!-- licenses:end -->

## Safety Considerations

**Drug Interactions**: The interaction query returned 100 records. The 20 retrieved for this report are all rated Moderate. They include:
- Antibiotics and antifungal-type agents: clarithromycin, azithromycin, fidaxomicin
- Cardiovascular and lipid-lowering drugs: amiodarone, nifedipine, simvastatin
- Antiviral and booster agents: atazanavir, cobicistat
- Oncology agents: afatinib, alpelisib, abiraterone, cabozantinib
- Others: hydrocortisone, eliglustat, rolapitant, tolbutamide, lidocaine, testosterone, apremilast, ginger

Please refer to the SmPC for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score (Evidence Level L5).

<!-- review:begin eu-lic-20261031-lusutrombopag-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The prediction is supported only by a model score (Evidence Level L5). No clinical trials or publications were found, the mechanism is plausible but unproven for this condition, and the only EU authorization is cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-lusutrombopag-1 -->

**To proceed, the following is needed:**
- Mechanism of action data confirmed from DrugBank
- Warnings and contraindications from the EMA package insert, which are required before safety screening
- A literature and trial search specific to inherited thrombocytopenias and TPO receptor agonists
- Characterization of the genetic subtype and residual megakaryopoiesis in the target patient population
- Clarification of the EU authorisation history (see the Quick Overview and the table under EU Market Information), and of regulatory feasibility for a new indication

<!-- review:begin eu-lic-20261201s-lusutrombopag-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Clarification of why the EU authorization was cancelled, and of regulatory feasibility for a new indication" Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-lusutrombopag-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "No clinical trials or publications were found, the mechanism is plausible but unproven for this condition, and the only EU authorization is " | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mulpleta (lusutrombopag) prescribing information, VANCOCIN ITALIA SRL](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a390aec3-6e77-45f8-95d3-d4b8c2eeee40) |
| 2026-12-01 | “why the EU authorization was cancelled” → EU authorisation history (pointer) | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

