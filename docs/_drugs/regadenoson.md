---
layout: default
title: Regadenoson
parent: AI Predictions (L5)
nav_order: 512
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Regadenoson: predicted new indication Anaphylaxis (evidence level L5). Approved use: Pharmacological stress agent for radionuclide myocardial perfusion im…"
monitor_inn: "Regadenoson"
predicted_indications: ["anaphylaxis", "food-dependent exercise-induced anaphylaxis", "esotropia", "pseudoallergy"]
---

# Regadenoson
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

## Regadenoson: From Diagnostic Stress Agent for Myocardial Perfusion Imaging to Anaphylaxis
{: .text-alpha }

## One-Sentence Summary

Regadenoson is a selective coronary vasodilator used as a pharmacological stress agent for radionuclide myocardial perfusion imaging (MPI) in adults who cannot exercise adequately.
The TxGNN model predicts it may be effective for **anaphylaxis**, but **no clinical trials and no publications** currently support this direction.
The prediction rests on model output alone, and the drug's vasodilating and blood-pressure-lowering profile raises a safety concern in this setting.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pharmacological stress agent for radionuclide myocardial perfusion imaging (MPI) in adult patients unable to undergo adequate exercise stress (diagnostic use only) |
| Predicted New Indication | Anaphylaxis |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for regadenoson: "Regadenoson is a low affinity agonist (K i ≈ 1.3 µM) for the A 2A adenosine receptor, with at least 10-fold lower affinity for the A 1 adenosine receptor (K i > 16.5 µM), and weak, if any, affinity for the A 2B and A 3 adenosine receptors. Activation of the A 2A adenosine receptor by regadenoson produces coronary vasodilation and increases coronary blood flow (CBF)." ([DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16), label version 2018-12-21; accessed 2026-11-19.) Pharmacology data indicate that regadenoson is a selective A2A adenosine receptor agonist that also has binding records at the A1, A2B and A3 receptors. Its established effect is coronary vasodilation, which is why it is used as a stress agent in MPI.

A theoretical link to anaphylaxis exists through A2A signalling. In preclinical models this pathway has anti-inflammatory and mast-cell-stabilizing effects, which could plausibly relate to allergic reactions. The same applies, more weakly, to the related predictions of food-dependent exercise-induced anaphylaxis and pseudoallergy.

However, the original indication (a diagnostic imaging aid) has little in common with treating a severe allergic emergency. Regadenoson causes vasodilation and lowering of blood pressure, which could be harmful in anaphylactic shock. The high TxGNN score is therefore a model prediction only and is not supported by any trial or published study.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for anaphylaxis.

Literature exists only for other conditions, and it shows adverse effects rather than benefit:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18513639](https://pubmed.ncbi.nlm.nih.gov/18513639/) | 2008 | Randomized, double-blind, placebo-controlled safety trial | J Nucl Cardiol | Safety of regadenoson in patients with mild and moderate asthma, who are at risk of adenosine-induced bronchoconstriction |
| [40142667](https://pubmed.ncbi.nlm.nih.gov/40142667/) | 2025 | Real-world safety analysis | J Clin Med | Disproportionality analysis of adverse event reports in the FDA Adverse Event Reporting System (FAERS) |
| [34308528](https://pubmed.ncbi.nlm.nih.gov/34308528/) | 2022 | Case report | J Nucl Cardiol | Hemiplegic migraine episode triggered by regadenoson |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/001176 | Rapiscan | regadenoson | Valid |

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-regadenoson-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Rapiscan (EMA product number EMEA/H/C/001176), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> This medicinal product is for diagnostic use only.
> Rapiscan is a selective coronary vasodilator for use in adults as a pharmacological stress agent for:
> • myocardial perfusion imaging (MPI) in patients unable to undergo adequate exercise stress.
> • the measurement of fractional flow reserve (FFR) of a single coronary artery stenosis during invasive coronary angiography, when repeated FFR measurements are not anticipated (see sections 4.2 and 5.1).

Source: [Rapiscan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/rapiscan-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001176; product information updated 17/12/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-regadenoson-1 -->

## Safety Considerations

**Contraindications (from knowledge graph, not label text):** The TxGNN knowledge graph lists contraindication links with the following conditions. These are model-derived and must be confirmed against the SmPC.
- Cardiovascular: atrioventricular block, sick sinus syndrome, hypotensive disorder, hypertension, aortic and mitral valve stenosis, coronary artery disease, carotid stenosis, pericarditis and pericardial effusion, transient ischemic attack, vertebrobasilar insufficiency
- Respiratory: asthma, chronic obstructive pulmonary disease, bronchial disease
- Neurological and autonomic: epilepsy, autonomic nervous system disease, Horner syndrome

**Drug Interactions:** Six moderate-level interactions were identified:
- Caffeine
- Dipyridamole
- Dyphylline
- Theophylline
- Aminophylline
- Oxtriphylline

Methylxanthines (caffeine, theophylline and related drugs) and dipyridamole act on the adenosine pathway and may alter the response to regadenoson.

**Additional signals from the literature:** Headache and a case of hemiplegic migraine have been reported after regadenoson. A randomized safety trial examined its use in mild and moderate asthma.

For label warnings and contraindications, please refer to the SmPC.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The anaphylaxis prediction has no clinical trial or literature support (Evidence Level L5). The drug's vasodilatory and hypotensive effects work against its use in a condition marked by circulatory collapse.

<!-- review:begin eu-lic-20261106-regadenoson-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The drug's vasodilatory and hypotensive effects work against its use in a condition marked by circulatory collapse. The EU authorization is also cancelled." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-regadenoson-1 -->

**To proceed, the following is needed:**
- Mechanism of action data (MOA) and a clear rationale for how A2A agonism could benefit anaphylaxis without causing harmful hypotension
- Preclinical studies (mast cell and animal anaphylaxis models) showing a benefit
- Label warnings and contraindications from the EMA package insert, to allow a formal safety screen
- Assessment of whether a short-acting diagnostic agent is suitable for any therapeutic use, including route and dosing
- Reassessment of the lower-ranked predictions (such as headache and migraine), which currently indicate harm rather than benefit

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "The EU authorization is also cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Rapiscan added as a quotation | Added a sourced section | [Rapiscan — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/rapiscan-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

