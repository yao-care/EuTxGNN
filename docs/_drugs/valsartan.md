---
layout: default
title: Valsartan
parent: Medium Evidence (L3-L4)
nav_order: 655
evidence_level: L4
indication_count: 6
last_modified_at: 2026-11-20
description: "Valsartan: predicted new indication Malignant hypertensive renal disease (evidence level L4). Approved use: Paediatric and adult symptomatic chronic heart failure (Entresto…"
monitor_inn: "Valsartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
---

# Valsartan
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **6** 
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

## Valsartan: From Essential Hypertension and Heart Failure to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Valsartan is an angiotensin II receptor blocker, originally used to treat essential hypertension and, in combination with sacubitril, chronic heart failure.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, but **no clinical trials** and only **1 indirect publication** (which tests a different drug) currently support this direction.
The prediction rests mainly on the model score and mechanistic plausibility.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Paediatric and adult symptomatic chronic heart failure (Entresto, Neparvis); essential hypertension (Dafiro, Copalia, Exforge and related combinations) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L4 |
| EU Market Status | Marketed (valid licences: 9 of 11) |
| Number of Authorizations | 11 (valid: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for valsartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Diovan (valsartan) blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213), label version 2026-08-11; accessed 2026-11-19.) Based on known pharmacology, valsartan is an angiotensin II type 1 (AT1) receptor blocker. Its efficacy in essential hypertension and, as part of sacubitril/valsartan, in heart failure with reduced ejection fraction is established, and mechanistically it may be applicable to malignant hypertensive renal disease.

Severe hypertension with kidney injury is strongly driven by angiotensin II. Blocking the AT1 receptor could plausibly reduce angiotensin II-mediated vascular injury and nephrosclerosis. Valsartan is already indicated for hypertension, so the new indication is a more severe form of the same disease family.

The supporting literature is indirect. The only paper retrieved for this indication (PMID 24368192) studies avosentan, an endothelin antagonist, in a rat model of hypertensive nephropathy, and does not test valsartan.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | Preclinical | Pharmacological Research | Avosentan (an endothelin antagonist, not valsartan) protected against hypertensive nephropathy in double transgenic rats at doses that did not cause fluid retention. Indirect evidence only. |

---

## EU Market Information

The current EU authorisation status is shown in the Quick Overview and in the table under EU Market Information. The five main ones are listed below.

<!-- review:begin eu-lic-20261106-valsartan-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The drug is marketed in this country: 9 of 9 licences are valid." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Updated 2026-12-01: present-tense EU authorisation/marketing statement removed; current status in the Quick Overview and the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-valsartan-2 -->

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000716 | Exforge | valsartan; amlodipine (as amlodipine besilate) | Valid |
| EMEA/H/C/000774 | Copalia | valsartan; amlodipine (as amlodipine besilate) | Valid |
| EMEA/H/C/000776 | Dafiro | amlodipine; valsartan | Valid |
| EMEA/H/C/001068 | Exforge HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Valid |
| EMEA/H/C/001159 | Copalia HCT | amlodipine; valsartan; hydrochlorothiazide | Valid |
| EMEA/H/C/001160 | Dafiro HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Valid |
| EMEA/H/C/004037 | Amlodipine / Valsartan Mylan | amlodipine besilate; valsartan | Valid |
| EMEA/H/C/004062 | Entresto | sacubitril; valsartan | Valid |
| EMEA/H/C/004343 | Neparvis | sacubitril; valsartan | Valid |
| EMEA/H/C/000775 | Imprida | valsartan; amlodipine (as amlodipine besilate) | Withdrawn |
| EMEA/H/C/001161 | Imprida HCT | amlodipine; valsartan; hydrochlorothiazide | Lapsed |

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease links from the TxGNN knowledge graph, not label text): liver failure and liver disease, hepatic coma and encephalopathy, pancreatitis, gallbladder disease, angioedema (including RAS-blocker-induced and hereditary forms), systemic lupus erythematosus, potassium deficiency, diabetes mellitus and diabetic ketoacidosis, hyperuricemia and gout, neutropenia and agranulocytosis, hypotensive disorder, hyperparathyroidism, hypercalcemia, anuria, renal artery obstruction and impaired renal function.
- **Drug Interactions**: 100 interactions were found in total. Major interactions are listed with **potassium bicarbonate** and **potassium chloride**, which carry a risk of hyperkalaemia. Moderate interactions include **insulins** (multiple formulations), **exenatide**, **hydrocortisone**, **eluxadoline** and **polyethylene glycol with electrolytes**.
- **Indication-specific caution**: for renovascular forms of hypertension, ARBs can precipitate renal failure in bilateral renal artery stenosis. This is relevant to the renal and renovascular targets.

Please refer to the SmPC for the full warnings and contraindications, because label-based safety data could not be retrieved.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high and the AT1-blockade mechanism is plausible. However, there are no clinical trials, the only paper concerns a different drug. Evidence is limited to model prediction and indirect preclinical support (L4).

<!-- review:begin eu-lic-20261106-valsartan-3 -->

> **Review correction (2026-11-24)**: Originally stated: "However, there are no clinical trials, the only paper concerns a different drug, and all EU authorizations for valsartan-containing products are cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-valsartan-3 -->

**To proceed, the following is needed:**
- Mechanism of action data for valsartan
- Label-based warnings and contraindications from the SmPC
- Direct evidence for valsartan, or other AT1 receptor blockers, in malignant hypertensive renal disease (preclinical or clinical)
- A renal safety plan covering renal artery stenosis, potassium and renal function monitoring

<!-- review:begin eu-lic-20261106-valsartan-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Direct evidence for valsartan, or other AT1 receptor blockers, in malignant hypertensive renal disease (preclinical or clinical) / Review of the current regulatory status, given that all nine licences are valid" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-valsartan-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Review of the current regulatory status, given that all nine licences are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | Removed: ": 9 of 9 licences are valid" | Corrected (revised 2026-12-01; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "and all EU authorizations for valsartan-containing products are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

