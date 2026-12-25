---
layout: default
title: Ipilimumab
parent: AI Predictions (L5)
nav_order: 333
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Ipilimumab: predicted new indication Choroideremia (evidence level L5). Approved use: Advanced (unresectable or metastatic) melanoma…"
monitor_inn: "Ipilimumab"
predicted_indications: ["choroideremia"]
---

# Ipilimumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Ipilimumab: From Advanced Melanoma to Choroideremia
{: .text-alpha }

## One-Sentence Summary

Ipilimumab (Yervoy) is an anti-CTLA-4 antibody, originally used to treat advanced melanoma and, in combination with nivolumab, several other cancers. The TxGNN model's top-ranked prediction is **choroideremia** (score 0.9906), but this prediction has **no clinical trials and no publications** behind it and is not biologically plausible. The data compiled for this report show far stronger support for the melanoma subtypes ranked below it, especially **non-cutaneous melanoma** (21 trials listed, 6 publications) and **acral lentiginous melanoma** (4 trials, 5 publications).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Advanced (unresectable or metastatic) melanoma, with additional combination indications (see below) |
| Predicted New Indication | Choroideremia |
| TxGNN Prediction Score | 0.9906 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ipilimumab: "CTLA-4 is a negative regulator of T-cell activity. Ipilimumab is a monoclonal antibody that binds to CTLA-4 and blocks the interaction of CTLA-4 with its ligands, CD80/CD86. Blockade of CTLA-4 has been shown to augment T-cell activation and proliferation, including the activation and proliferation of tumor infiltrating T-effector cells." ([DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66), label version 2026-08-20; accessed 2026-11-19.) Ipilimumab is known to be a CTLA-4 checkpoint inhibitor. It enhances T-cell priming and activation, and its efficacy in melanoma is established.

**Choroideremia is not a plausible target.** It is an X-linked inherited retinal degeneration caused by loss of function of the CHM (REP1) gene. It is neither an immune-mediated nor an oncologic disease, so CTLA-4 blockade has no credible mechanistic connection. The high score (0.9906) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Immune checkpoint inhibition could also add ocular immune-related toxicity risk in an already degenerating retina.

**Better-supported predictions in the same list** are all melanoma subtypes: epithelioid cell melanoma, eyelid melanoma, scrotum melanoma, lentigo maligna melanoma, acral lentiginous melanoma, nodular melanoma, balloon cell melanoma and CDK4-linked melanoma. Most of these fall under the already approved advanced melanoma indication, so they are subtype-specific extensions rather than true repurposing. The report therefore also summarizes evidence for rank 7 below.

---

## Clinical Trial Evidence

**Choroideremia (rank 1):** Currently no related clinical trials registered.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02626962](https://clinicaltrials.gov/study/NCT02626962) | Phase 2 | Completed | 52 | Nivolumab plus ipilimumab in previously untreated metastatic uveal melanoma (single arm); most direct evidence |
| [NCT05598853](https://clinicaltrials.gov/study/NCT05598853) | Phase 1 | Active, not recruiting | 26 | Intrathecal plus systemic anti-PD1/anti-CTLA-4 in leptomeningeal metastases from NSCLC or melanoma |
| [NCT02983045](https://clinicaltrials.gov/study/NCT02983045) | Phase 1/2 | Completed | 557 | NKTR-214 with nivolumab, and a triplet with ipilimumab, in multiple solid tumors |
| [NCT02278887](https://clinicaltrials.gov/study/NCT02278887) | Phase 3 | Completed | 168 | TIL cell therapy vs ipilimumab in metastatic melanoma (ipilimumab is the comparator) |
| [NCT02506153](https://clinicaltrials.gov/study/NCT02506153) | Phase 3 | Active, not recruiting | 1301 | Pembrolizumab vs high-dose interferon or ipilimumab in high-risk resected melanoma |
| [NCT03235245](https://clinicaltrials.gov/study/NCT03235245) | Phase 2 | Active, not recruiting | 271 | Encorafenib/binimetinib followed by ipilimumab/nivolumab vs immediate ipilimumab/nivolumab in BRAF V600 melanoma |
| [NCT04250246](https://clinicaltrials.gov/study/NCT04250246) | Phase 2 | Unknown | 184 | Nivolumab plus ipilimumab with or without guadecitabine in anti-PD-1-resistant melanoma and NSCLC |
| [NCT04940299](https://clinicaltrials.gov/study/NCT04940299) | Phase 2 | Active, not recruiting | 35 | Tocilizumab with ipilimumab and nivolumab in advanced melanoma, NSCLC or urothelial carcinoma |
| [NCT01769222](https://clinicaltrials.gov/study/NCT01769222) | Phase 1 | Terminated | 3 | Intratumoral ipilimumab plus local radiation in melanoma, lymphoma and colorectal cancer |
| [NCT04434560](https://clinicaltrials.gov/study/NCT04434560) | Phase 2 | Terminated | 1 | Neoadjuvant nivolumab/ipilimumab with surgery and radiosurgery in resectable brain metastases |

**Reference: acral lentiginous melanoma (rank 7)**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02978443](https://clinicaltrials.gov/study/NCT02978443) | Phase 2 | Terminated | 14 | Nivolumab plus ipilimumab in mucosal and acral lentiginous melanoma; limited power |
| [NCT04511013](https://clinicaltrials.gov/study/NCT04511013) | Phase 2 | Recruiting | 112 | Encorafenib/binimetinib/nivolumab vs ipilimumab/nivolumab in BRAF-mutant melanoma with brain metastases |
| [NCT02519322](https://clinicaltrials.gov/study/NCT02519322) | Phase 2 | Completed | 53 | Neoadjuvant and adjuvant checkpoint blockade in stage III or oligometastatic stage IV melanoma |
| [NCT07155317](https://clinicaltrials.gov/study/NCT07155317) | Phase 2 | Recruiting | 99 | Time-of-day-specified ipilimumab/nivolumab in advanced melanoma |

Many of the trials above test other agents, with ipilimumab as a comparator or a combination partner, so they are indirect evidence.

---

## Literature Evidence

**Choroideremia (rank 1):** Currently no related literature available.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24999899](https://pubmed.ncbi.nlm.nih.gov/24999899/) | 2014 | Cohort | Med J Aust | Ipilimumab in pretreated cutaneous, uveal and mucosal melanoma; efficacy and tolerability in routine care |
| [29466692](https://pubmed.ncbi.nlm.nih.gov/29466692/) | 2018 | Review | Discov Med | Anti-PD-1 antibodies, alone or with ipilimumab, are standard frontline therapy for advanced melanoma |
| [28183255](https://pubmed.ncbi.nlm.nih.gov/28183255/) | 2018 | Review | Curr Cancer Drug Targets | Systematic review of adjuvant treatment trials in melanoma |
| [37887546](https://pubmed.ncbi.nlm.nih.gov/37887546/) | 2023 | Cohort | Curr Oncol | Anti-PD-1 alone or with ipilimumab in younger vs older adults with advanced melanoma |
| [42178946](https://pubmed.ncbi.nlm.nih.gov/42178946/) | 2026 | Cohort | Pigment Cell Melanoma Res | Poliosis as a side effect of immunotherapy in cutaneous and non-cutaneous melanoma |
| [40236344](https://pubmed.ncbi.nlm.nih.gov/40236344/) | 2025 | Case report | Cureus | Melanoma metastasis to the transverse colon; immunotherapy carries gastrointestinal perforation risk |

No randomized controlled trial publications are included for any prediction.

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002213 | Yervoy | Ipilimumab | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lic-20261201s-ipilimumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "This authorization is recorded as valid: the drug is marketed in this country, with 1 valid licence out of 1." Removed fixed licence counts/status (review 2026-12-01) because they change with the weekly EMA data. The current number and status of EU marketing authorisations for this drug are shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201s-ipilimumab-1 -->

---

<!-- review:begin eu-lsmpc-20261225-ipilimumab-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Yervoy (EMA product number EMEA/H/C/002213), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Melanoma
> YERVOY as monotherapy or in combination with nivolumab is indicated for the treatment of advanced (unresectable or metastatic) melanoma in adults and adolescents 12 years of age and older (see section 4.4).

Source: [Yervoy — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/yervoy-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/002213; product information updated 24/06/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-ipilimumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (anti-CTLA-4 monoclonal antibody) |
| Myelosuppression Risk | Please refer to the SmPC warnings and precautions |
| Emetogenicity Classification | Please refer to the SmPC warnings and precautions |
| Monitoring Items | Please refer to the SmPC warnings and precautions |
| Handling Protection | Please refer to the SmPC warnings and precautions |

---

## Safety Considerations

**Drug Interactions** (100 interactions recorded; examples):
- **Major:** anticoagulants including apixaban, betrixaban, edoxaban, dalteparin, argatroban, bivalirudin, desirudin and danaparoid
- **Moderate:** corticosteroids (hydrocortisone, prednisone, prednisolone, dexamethasone, betamethasone, budesonide, triamcinolone), metronidazole, tinidazole, naltrexone, rosuvastatin and simvastatin

Corticosteroids are commonly used to treat immune-related adverse events, so their interaction with ipilimumab warrants clinical attention.

**Other points from the literature:** Case reports describe serious immune-related adverse events with ipilimumab plus nivolumab, including fatal myocarditis with rhabdomyolysis and encephalitis. Ocular immune-related toxicity is a particular concern for any eye-related use.

Warnings and contraindications from the product label were not available. Please refer to the SmPC for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold** (for choroideremia)

**Rationale:**
- Choroideremia is a genetic retinal degeneration with no immune or oncologic mechanism, and the prediction has no trials or literature behind it. The high score is likely a model artifact, and the evidence level is L5.
- Among the other predictions, **acral lentiginous melanoma** was rated "Proceed with Guardrails" (L2). However, it largely falls within the already approved melanoma indication, so it is a subtype extension rather than true repurposing. The evidence is mostly phase 2, small, or indirect.

**To proceed, the following is needed:**
- Do not pursue choroideremia unless a credible biological rationale emerges.
- Mechanism of action data (MOA) for ipilimumab.
- Warnings and contraindications from the SmPC (currently a blocking gap for safety screening).
- For melanoma subtypes: subtype-specific efficacy data, ideally from randomized trials, and an immune-related adverse event monitoring plan, including ocular toxicity.

<!-- review:begin eu-lic-20261106-ipilimumab-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Warnings and contraindications from the SmPC (currently a blocking gap for safety screening). / Clarification of the cancelled EU authorization status and whether other valid products exist." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-ipilimumab-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Clarification of the cancelled EU authorization status and whether other valid products exist" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66) |
| 2026-12-01 | “recorded as valid … 1 valid licence out of 1” → removed | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Yervoy added as a quotation | Added a sourced section | [Yervoy — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/yervoy-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

