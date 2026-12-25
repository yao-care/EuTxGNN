---
layout: default
title: Travoprost
parent: AI Predictions (L5)
nav_order: 638
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Travoprost: predicted new indication Visceral calciphylaxis (evidence level L5). Approved use: Decrease of elevated intraocular pressure in adult patients with ocul…"
monitor_inn: "Travoprost"
predicted_indications: ["visceral calciphylaxis", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis", "idiopathic spontaneous coronary artery dissection", "hemangioendothelioma"]
---

# Travoprost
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

## Travoprost: From Ocular Hypertension and Open-Angle Glaucoma to Visceral Calciphylaxis
{: .text-alpha }

## One-Sentence Summary

Travoprost is a topical prostaglandin F2-alpha analogue originally used to lower elevated intraocular pressure in ocular hypertension and open-angle glaucoma.
The TxGNN model predicts it may be effective for **visceral calciphylaxis**, but **no clinical trials and no publications** currently support this specific prediction.
The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Decrease of elevated intraocular pressure in adult patients with ocular hypertension or open-angle glaucoma; also in paediatric patients with ocular hypertension or paediatric glaucoma |
| Predicted New Indication | Visceral calciphylaxis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 3) |
| Number of Authorizations | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for travoprost: "Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time." ([DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5), label version 2026-09-28; accessed 2026-11-19.) Travoprost is known to be a prostaglandin F2-alpha analogue (FP receptor agonist) given as an eye drop, and it lowers eye pressure by increasing fluid outflow from the eye. Its efficacy in glaucoma is well established.

No plausible link between this mechanism and the vascular calcification pathways of visceral calciphylaxis is documented in the data. Eye drops also give very low systemic exposure, so reaching the vascular beds involved at effective concentrations is doubtful. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top-ranked predictions (thoracic outlet syndromes, angiodysplasia of stomach, blue toe syndrome, spontaneous coronary artery dissection, lymphangiectasis, hemangioendothelioma) are likewise supported by prediction only. The only evidence found for any prediction is a set of ophthalmic studies and one case report linked to the "vascular disease" and "hemangioendothelioma" predictions, discussed below.

## Clinical Trial Evidence

Currently no clinical trials are registered for travoprost in visceral calciphylaxis.

For context, the broader "vascular disease" prediction (rank 5) matched 10 travoprost trials. All concern glaucoma or ocular hypertension (the approved use) or ocular side effects, and none tests treatment of vascular disease:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00308945](https://clinicaltrials.gov/study/NCT00308945) | Phase 4 | Completed | 20 | Travoprost vs latanoprost effect on retinal vascular diameter and choroidal blood flow in glaucoma; the only trial with a vascular endpoint, but ocular and pharmacodynamic |
| [NCT02136589](https://clinicaltrials.gov/study/NCT02136589) | Phase 4 | Completed | 40 | NSAID pretreatment and travoprost-induced conjunctival hyperemia |
| [NCT02140060](https://clinicaltrials.gov/study/NCT02140060) | Phase 2 | Completed | 327 | Travoprost/brinzolamide fixed combination for IOP lowering |
| [NCT00293800](https://clinicaltrials.gov/study/NCT00293800) | Phase 3 | Completed | 173 | Glaucoma therapy in open-angle glaucoma or ocular hypertension |
| [NCT00293761](https://clinicaltrials.gov/study/NCT00293761) | Phase 3 | Completed | 109 | Glaucoma therapy in open-angle glaucoma or ocular hypertension |
| [NCT00293787](https://clinicaltrials.gov/study/NCT00293787) | Phase 3 | Completed | 156 | Glaucoma therapy in open-angle glaucoma or ocular hypertension |
| [NCT00760539](https://clinicaltrials.gov/study/NCT00760539) | Phase 3 | Completed | 87 | Travoprost/timolol BAC-free vs standard combination (Japan) |
| [NCT00672997](https://clinicaltrials.gov/study/NCT00672997) | Phase 3 | Completed | 301 | Travoprost/timolol BAC-free vs standard combination (US) |
| [NCT01510145](https://clinicaltrials.gov/study/NCT01510145) | Phase 4 | Completed | 191 | BAK-free travoprost in patients switching from latanoprost |
| [NCT00047554](https://clinicaltrials.gov/study/NCT00047554) | N/A | Terminated | 336 | Five-year safety study of iris pigmentation changes with Travatan |

These trials support the original indication, not repurposing.

## Literature Evidence

No publications are available for visceral calciphylaxis. The publications matched to related predictions are ophthalmic. A selection:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19107053](https://pubmed.ncbi.nlm.nih.gov/19107053/) | 2008 | Case report | Journal francais d'ophtalmologie | Uveal effusion with exudative retinal detachment induced by topical travoprost in a patient with Sturge-Weber-Krabbe syndrome (matched to hemangioendothelioma; an adverse event, not a benefit) |
| [22167538](https://pubmed.ncbi.nlm.nih.gov/22167538/) | 2012 | Meta-analysis | European Journal of Ophthalmology | IOP-lowering and tolerability of prostaglandin-timolol fixed combinations |
| [23231442](https://pubmed.ncbi.nlm.nih.gov/23231442/) | 2013 | Meta-analysis | J Ocul Pharmacol Ther | Prostaglandin analogs with timolol, fixed vs unfixed combinations, in open-angle glaucoma |
| [25867658](https://pubmed.ncbi.nlm.nih.gov/25867658/) | 2015 | Systematic review / meta-analysis | Curr Med Res Opin | Efficacy and tolerability of prostaglandin-timolol fixed combinations |
| [31335731](https://pubmed.ncbi.nlm.nih.gov/31335731/) | 2019 | Systematic review | Medicine | Protocol evaluating travoprost efficacy in glaucoma |
| [19019922](https://pubmed.ncbi.nlm.nih.gov/19019922/) | 2009 | Meta-analysis | Br J Ophthalmol | Conjunctival hyperaemia with latanoprost vs travoprost and bimatoprost |
| [12648301](https://pubmed.ncbi.nlm.nih.gov/12648301/) | 2003 | Review | J Ocul Pharmacol Ther | Conjunctival hyperemia with topical prostaglandins |

None of these tests travoprost for a non-ocular vascular condition.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000390 | Travatan | travoprost | Valid |
| EMEA/H/C/002738 | Izba | travoprost | Valid |
| EMEA/H/C/000665 | DuoTrav | travoprost; timolol | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-travoprost-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Izba (EMA product number EMEA/H/C/002738), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Decrease of elevated intraocular pressure in adult patients with ocular hypertension or open-angle glaucoma (see section 5.1).
> Decrease of elevated intraocular pressure in paediatric patients aged 3 years to &lt;18 years with ocular hypertension or paediatric glaucoma (see section 5.1).

Source: [Izba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/izba-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002738; product information updated 27/01/2025; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-travoprost-1 -->

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text)**: uveitis, iris disease, ciliary body disease, panuveitis, iritis, cystoid macular edema, macular retinal edema.
- **Drug Interactions**: 49 potential interactions were found in the DDI database, all with an unknown severity level. Examples include calcitriol, pantoprazole, sucralfate, morphine, metformin, omeprazole, rosiglitazone, prednisone, simvastatin and acetylsalicylic acid. Their clinical significance is not established.
- **Case-report signal**: uveal effusion has been reported with topical travoprost in a patient with an abnormal vascular malformation (Sturge-Weber-Krabbe syndrome), suggesting caution in patients with abnormal ocular vasculature.
- **Common ocular effect**: conjunctival hyperemia is frequently reported with travoprost.

Please refer to the SmPC for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for visceral calciphylaxis is supported only by the model score (L5), with no trials or publications, no documented mechanistic link, and minimal systemic exposure from the eye-drop formulation. The ophthalmic evidence found supports only the original glaucoma indication.

<!-- review:begin eu-lic-20261106-travoprost-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The ophthalmic evidence found supports only the original glaucoma indication. In addition, both EU authorizations are cancelled." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-travoprost-1 -->

**To proceed, the following is needed:**
- Mechanism of action data, and a mechanistic rationale connecting FP receptor agonism to calcification or vascular pathways
- Preclinical studies (for example, in models of vascular calcification) testing relevance
- Evaluation of route and formulation, since a topical ophthalmic product is unlikely to reach the target tissues
- Safety information from the SmPC, which is currently missing
- A review of whether any other lower-ranked prediction has a more plausible mechanism

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "In addition, both EU authorizations are cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Izba added as a quotation | Added a sourced section | [Izba — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/izba-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

