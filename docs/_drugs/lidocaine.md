---
layout: default
title: Lidocaine
parent: AI Predictions (L5)
nav_order: 367
evidence_level: L5
indication_count: 10
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-11-20
description: "Lidocaine: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). Approved use: Treatment of primary premature ejaculation in adult men"
---

# Lidocaine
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

## Lidocaine: From Primary Premature Ejaculation to Punctate Epithelial Keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Lidocaine is a local anaesthetic that has been authorised in the EU (as Fortacin; current status: see the Quick Overview and the table under EU Market Information) for the treatment of primary premature ejaculation in adult men.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**, but **no clinical trials and no publications** directly study lidocaine in this disease, so the prediction rests on the model score alone.

<!-- review:begin eu-lic-20261201e-lidocaine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "authorised in the EU (as Fortacin) for" The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-lidocaine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of primary premature ejaculation in adult men |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 2) |
| Number of Authorizations | 2 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lidocaine: "Lidocaine hydrochloride exerts an antiarrhythmic effect by increasing the electrical stimulation threshold of the ventricle during diastole. In usual therapeutic doses, lidocaine hydrochloride produces no change in myocardial contractility, in systemic arterial pressure, or in absolute refractory period." ([DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0), label version 2026-02-20; accessed 2026-11-19.) Lidocaine is generally known as a sodium channel blocker that reduces sensory nerve signalling, and in the EU it is authorised for primary premature ejaculation. This is a topical use that works by dulling local sensation.

The predicted disease is an inflammatory condition of the ocular surface. A topical anaesthetic could in theory relieve surface pain or discomfort. However, there is no evidence that lidocaine changes the course of this disease. Topical anaesthetics can also impair corneal epithelial healing, which raises a plausible safety concern for a condition that already involves corneal epithelial damage. The prediction should therefore be read as a hypothesis, not as supported benefit.

For context, other ocular predictions for lidocaine in the same list (papillary conjunctivitis, rosacea conjunctivitis, exposure keratitis, atopic conjunctivitis) also have no direct trial support. The top-ranked prediction itself has no retrieved studies.

## Clinical Trial Evidence

Currently no related clinical trials registered for punctate epithelial keratoconjunctivitis.

## Literature Evidence

Currently no related literature available for punctate epithelial keratoconjunctivitis.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002693 | Fortacin | lidocaine; prilocaine | Valid |
| EMEA/H/C/005298 | Senstend | lidocaine; prilocaine | Withdrawn |

<!-- licenses:end -->

## Safety Considerations

- **Knowledge-graph contraindication relations** (recorded in the TxGNN knowledge graph, not taken from label text): hypertension and hypertensive disorder, liver failure, liver disease and cirrhosis, kidney disease, epilepsy, adrenocortical insufficiency and Addison disease, hypothyroidism, open-angle glaucoma, herpes simplex virus keratitis, varicella zoster infection, atopic eczema, osteoporosis, psychotic and other mental disorders, fungal infections, gastritis and others. These should be verified against the SmPC.
- **Drug Interactions** (100 interactions recorded; examples):
  - Major: bupropion
  - Moderate: aprepitant, cimetidine, liposomal morphine, obeticholic acid, polyethylene glycol (3350 with electrolytes), picosulfuric acid, sodium sulfate
  - Minor: dexamethasone, omeprazole, and aminoglycosides such as kanamycin, neomycin and streptomycin
- **Other concerns noted in the compiled literature**: neuropsychiatric and cardiac adverse effects with systemic lidocaine, and a case of methemoglobinemia with combined topical lidocaine and benzocaine. For this prediction in particular, topical anaesthetics may delay corneal epithelial healing.

Warnings and contraindications from the EU label were not available. Please refer to the SmPC for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no trials or publications on lidocaine in punctate epithelial keratoconjunctivitis (Evidence Level L5). The only plausible mechanism is symptomatic, and a topical anaesthetic could harm corneal healing.

**To proceed, the following is needed:**
- Mechanism of action data for lidocaine
- Preclinical or clinical evidence in punctate epithelial keratoconjunctivitis, including ocular surface safety
- EU SmPC warnings and contraindications
- Assessment of whether an ophthalmic formulation and route would be feasible, since the EU lidocaine products in the table (Fortacin and Senstend, lidocaine with prilocaine) are for premature ejaculation
- For context, among the other predictions only atopic conjunctivitis (mechanistic and physiological literature) and conjunctival disorder (procedural anaesthesia trials) have any related material. Neither directly supports treating a disease with lidocaine, so both remain research questions.

<!-- review:begin eu-lic-20261201s-lidocaine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Assessment of whether an ophthalmic formulation and route would be feasible, since the only authorised product is for premature ejaculation" Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-lidocaine-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0) |
| 2026-12-01 | “the only authorised product is for premature ejaculation” → the named products are for premature ejaculation | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-01 | "authorised in the EU (as Fortacin) for" → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

