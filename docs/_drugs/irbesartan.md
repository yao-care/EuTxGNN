---
layout: default
title: Irbesartan
parent: AI Predictions (L5)
nav_order: 334
drugbank_id: DB01029
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Irbesartan: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Treatment of essential hypertension. Treatment of renal disease in pa…"
monitor_inn: "Irbesartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia"]
---

# Irbesartan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Irbesartan: From Essential Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Irbesartan is an angiotensin II receptor blocker, originally used to treat essential hypertension and renal disease in patients with hypertension and type 2 diabetes.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, with a very high prediction score.
However, **no clinical trials and no publications** currently support this specific prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of essential hypertension. Treatment of renal disease in patients with hypertension and type-2 diabetes mellitus as part of an antihypertensive medicinal-product regimen. |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 10 of 13) |
| Number of Authorizations | 13 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for irbesartan: "Angiotensin II is a potent vasoconstrictor formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. […] Irbesartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively binding to the AT 1 angiotensin II receptor found in many tissues (e.g., vascular smooth muscle, adrenal gland)." ([DailyMed: Avapro (irbesartan) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98), label version 2026-08-24; accessed 2026-11-19.) Based on known pharmacology, irbesartan is an AT1 receptor blocker (an angiotensin II receptor antagonist). Its efficacy in hypertension and in renal disease associated with hypertension and type 2 diabetes is already established.

Malignant hypertensive renal disease is kidney injury driven by severe, accelerated hypertension, which is closely related to the approved indications. Blocking the renin-angiotensin system could lower blood pressure and reduce renal injury, so the prediction is biologically plausible as a close extension of the approved use.

There are important caveats. Malignant hypertension is a hypertensive emergency, usually managed with intravenous agents. ARBs also carry risks of acute kidney injury and hyperkalaemia in this setting. The high TxGNN score is a network-based prediction and not clinical proof.

Other top predictions (pulmonary hypertension subtypes) likewise have no clinical trial support. Only preclinical or indirect literature exists for the hypoxia-related pulmonary hypertension prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

<!-- review:begin eu-lic-20261106-irbesartan-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All five authorizations are valid; irbesartan as a single agent is currently marketed." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-irbesartan-1 -->

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000141 | Aprovel | irbesartan | Valid |
| EMEA/H/C/000142 | Karvea | irbesartan | Valid |
| EMEA/H/C/000785 | Irbesartan Zentiva | irbesartan | Valid |
| EMEA/H/C/000962 | Ifirmasta | irbesartan hydrochloride | Valid |
| EMEA/H/C/001093 | Irbesartan Teva |  | Valid |
| EMEA/H/C/000221 | Karvezide | irbesartan; hydrochlorothiazide | Valid |
| EMEA/H/C/000222 | CoAprovel | irbesartan; hydrochlorothiazide | Valid |
| EMEA/H/C/000783 | Irbesartan Hydrochlorothiazide Zentiva | irbesartan; hydrochlorothiazide | Valid |
| EMEA/H/C/001112 | Irbesartan/Hydrochlorothiazide Teva | irbesartan; hydrochlorothiazide | Valid |
| EMEA/H/C/002302 | Ifirmacombi | irbesartan; hydrochlorothiazide | Valid |
| EMEA/H/C/000786 | Irbesartan BMS | irbesartan | Withdrawn |
| EMEA/H/C/002510 | Sabervel | irbesartan | Expired |
| EMEA/H/C/000784 | Irbesartan Hydrochlorothiazide BMS | irbesartan; hydrochlorothiazide | Withdrawn |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-irbesartan-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Aprovel (EMA product number EMEA/H/C/000141), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Aprovel is indicated in adults for the treatment of essential hypertension.
> It is also indicated for the treatment of renal disease in adult patients with hypertension and type 2 diabetes mellitus as part of an antihypertensive medicinal product regimen (see sections 4.3, 4.4, 4.5 and 5.1).

Source: [Aprovel — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/aprovel-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000141; product information updated 19/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-irbesartan-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease contraindication links, not label text): angioedema (including RAAS-blocker-induced and hereditary forms), pancreatitis, systemic lupus erythematosus, anuria, renal artery obstruction, hypotensive disorders, hepatic coma/encephalopathy, diabetic ketoacidosis, gout, hypercalcaemia, hyperparathyroidism, myopathy/rhabdomyolysis, and potassium-related disorders such as familial periodic paralysis.
- **Drug Interactions**: 100 interactions were identified. The two Major interactions among those listed are **potassium citrate** and **potassium bicarbonate** (risk of hyperkalaemia). Moderate interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), acetylsalicylic acid, SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin), insulins (aspart, degludec), bupropion, aprepitant, morphine, dronabinol, and several bowel-preparation agents.
- **Setting-specific risk**: in renovascular hypertension, ARBs are a concern in bilateral renal artery stenosis or stenosis in a solitary kidney (risk of acute renal failure).

Please refer to the SmPC for the full label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible but has no clinical trial or literature support, resting only on the TxGNN score (evidence level L5). The condition is a hypertensive emergency where ARBs carry notable renal and potassium risks.

<!-- review:begin eu-lic-20261106-irbesartan-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The condition is a hypertensive emergency where ARBs carry notable renal and potassium risks, and the drug is marketed, with all 5 authorizations currently valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-irbesartan-2 -->

**To proceed, the following is needed:**
- Retrieval of EMA label warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A targeted literature search and trial registry review for irbesartan in malignant hypertension and hypertensive nephropathy
- Clarification of current EU regulatory status and available dosage forms and routes
- A safety assessment covering acute kidney injury and hyperkalaemia in severe hypertension
- Remapping of obsolete ontology terms (such as "susceptibility to ischemic stroke") before evaluating other predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All five authorizations are valid; irbesartan as a single agent is currently marketed" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: "with all 5 authorizations currently valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Avapro (irbesartan) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7885b2a8-be4e-48ab-8113-4e6ab791eb98) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Aprovel added as a quotation | Added a sourced section | [Aprovel — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/aprovel-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

