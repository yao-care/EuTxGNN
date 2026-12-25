---
layout: default
title: Nepafenac
parent: High Evidence (L1-L2)
nav_order: 424
evidence_level: L1
indication_count: 10
last_modified_at: 2026-12-25
description: "Nepafenac: predicted new indication Eye disease (evidence level L1). Approved use: Prevention and treatment of postoperative pain and inflammation assoc…"
monitor_inn: "Nepafenac"
predicted_indications: ["eye disease", "optic papillitis", "hypotrichosis simplex of the scalp", "seborrheic keratosis", "von Hippel anomaly", "congenital hypotrichosis milia", "mcpherson robertson cammarano syndrome", "lagophthalmos", "vulvar inverted follicular keratosis", "vitreous detachment"]
---

# Nepafenac
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **10** 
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

## Nepafenac: From Postoperative Ocular Pain and Inflammation to Eye Disease
{: .text-alpha }

## One-Sentence Summary

Nepafenac is a topical NSAID eye drop, originally used to prevent and treat pain and inflammation after cataract surgery and to reduce the risk of macular oedema after cataract surgery in diabetic patients.
The TxGNN model predicts it may be effective for **eye disease** (a broad category that largely overlaps with its approved use).
The data compiled for this report include **43 clinical trials** and **20 publications** (current EU authorisation status: see the Quick Overview and the table under EU Market Information).

<!-- review:begin eu-lic-20261201e-nepafenac-1 -->

> **Review correction (2026-12-01)**: Originally stated: ", though the registered EU product is now cancelled." The statement that the drug is (currently) authorised or marketed in the EU was rewritten (review 2026-12-01) because EMA authorisation status changes with the weekly EMA data; the current status is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261201e-nepafenac-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prevention and treatment of postoperative pain and inflammation associated with cataract surgery; reduction in the risk of postoperative macular oedema associated with cataract surgery in diabetic patients |
| Predicted New Indication | Eye disease |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L1 |
| EU Market Status | Marketed (valid licences: 1 of 1) |
| Number of Authorizations | 1 (valid: 1) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nepafenac: "After topical ocular dosing, nepafenac penetrates the cornea and is converted by ocular tissue hydrolases to amfenac, a NSAID. Nepafenac and amfenac are thought to inhibit the action of prostaglandin H synthase (cyclooxygenase), an enzyme required for prostaglandin production." ([DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547), label version 2026-04-01; accessed 2026-11-19.) From the published literature, nepafenac is a prodrug. Eye tissue enzymes convert it to amfenac, which inhibits COX-1 and COX-2. This lowers prostaglandin production, which in turn reduces ocular inflammation, pain, and breakdown of the blood-retinal barrier.

The predicted "eye disease" is very broad and mostly covers what the drug is already approved for. It is therefore closer to an extension of the approved use than true repurposing. Evidence for the more distinct retinal uses is smaller and less certain. These include epiretinal membrane surgery, diabetic macular oedema, retinal detachment surgery, and central serous chorioretinopathy. Studies show topical nepafenac and amfenac reach the back of the eye, which makes these uses plausible.

Other lower-ranked predictions in the model output are not supported by evidence:
- **Optic papillitis** (score 0.9984): Only a preclinical rabbit study of retinal oedema and one cataract trial are linked, and that trial does not study papillitis. The link looks like a mapping artefact. Evidence level L4, decision Hold.
- **Vitreous detachment** (score 0.9981): One Phase 4 biomarker trial (NCT07162818) in retinal detachment and proliferative vitreoretinopathy gives mechanistic but not clinical evidence. Evidence level L4, treated as a research question.
- **Hypotrichosis simplex of the scalp, seborrheic keratosis, von Hippel anomaly, congenital hypotrichosis milia, McPherson-Robertson-Cammarano syndrome, lagophthalmos, vulvar inverted follicular keratosis** (scores 99.80–0.9984): No trials or literature and no plausible mechanism. Evidence level L5, decision Hold.

## Clinical Trial Evidence

The table lists the 10 most relevant of the 43 trials linked to the top prediction, prioritising large, controlled studies of the labelled and retinal uses.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01109173](https://clinicaltrials.gov/study/NCT01109173) | Phase 3 | Completed | 2120 | Nepafenac 0.3% for prevention and treatment of ocular inflammation and pain after cataract surgery |
| [NCT01853072](https://clinicaltrials.gov/study/NCT01853072) | Phase 3 | Completed | 881 | Vehicle-controlled study of nepafenac 0.3% once daily in diabetic patients after cataract surgery |
| [NCT01872611](https://clinicaltrials.gov/study/NCT01872611) | Phase 3 | Completed | 819 | Same design as above, a parallel diabetic cataract-surgery study |
| [NCT01318499](https://clinicaltrials.gov/study/NCT01318499) | Phase 2 | Completed | 1342 | Nepafenac 0.3% vs 0.1% vs vehicle for inflammation and pain after cataract surgery |
| [NCT03025945](https://clinicaltrials.gov/study/NCT03025945) | N/A | Completed | 662 | Prevention of pseudophakic cystoid macular oedema with nepafenac 0.3% vs placebo |
| [NCT03499873](https://clinicaltrials.gov/study/NCT03499873) | Phase 3 | Completed | 448 | Clinical equivalence of generic nepafenac 0.3% to Ilevro for pain and inflammation after cataract surgery |
| [NCT00782717](https://clinicaltrials.gov/study/NCT00782717) | Phase 2 | Completed | 263 | Nevanac 0.1% vs vehicle for reducing macular oedema after cataract surgery in diabetic retinopathy |
| [NCT00333255](https://clinicaltrials.gov/study/NCT00333255) | Phase 3 | Completed | 267 | Nevanac 0.1% vs Acular LS for ocular inflammation after cataract surgery |
| [NCT00405730](https://clinicaltrials.gov/study/NCT00405730) | Phase 3 | Completed | 227 | European study of nepafenac 0.1% vs ketorolac and placebo for inflammation and pain after cataract surgery |
| [NCT00900887](https://clinicaltrials.gov/study/NCT00900887) | Phase 2 | Completed | 84 | Topical nepafenac or ketorolac for central thickness after photocoagulation in diabetic macular oedema |

Other registered trials explore off-label retinal uses, for example epiretinal membrane surgery ([NCT07736690](https://clinicaltrials.gov/study/NCT07736690), n=60) and retinal detachment ([NCT07162818](https://clinicaltrials.gov/study/NCT07162818), n=61). These are small, and their results were not available in the data compiled for this report.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39095467](https://pubmed.ncbi.nlm.nih.gov/39095467/) | 2024 | Systematic review / network meta-analysis | Eye (London) | Compared topical NSAIDs for macular oedema and visual outcome after phacoemulsification |
| [25686158](https://pubmed.ncbi.nlm.nih.gov/25686158/) | 2015 | Systematic review | Cochrane Database Syst Rev | Topical NSAIDs for diabetic cystoid macular oedema |
| [34120417](https://pubmed.ncbi.nlm.nih.gov/34120417/) | 2021 | RCT | Korean J Ophthalmol | Nepafenac 0.1% vs prednisolone 1% for inflammation control after micro-incisional cataract surgery |
| [34210237](https://pubmed.ncbi.nlm.nih.gov/34210237/) | 2022 | Review | Clin Exp Optom | Nepafenac in cataract surgery: reduces inflammation, pain, and macular oedema risk, with high ocular penetration |
| [26502088](https://pubmed.ncbi.nlm.nih.gov/26502088/) | 2016 | Review | Dev Ophthalmol | NSAIDs in the treatment of retinal diseases |
| [41039316](https://pubmed.ncbi.nlm.nih.gov/41039316/) | 2025 | Comparative study | BMC Ophthalmol | Analgesic efficacy of 7 topical NSAIDs for pain from panretinal photocoagulation |
| [26474497](https://pubmed.ncbi.nlm.nih.gov/26474497/) | 2016 | Preclinical / PK | Exp Eye Res | Nepafenac and amfenac distribute to the posterior segment of the eye |
| [17259381](https://pubmed.ncbi.nlm.nih.gov/17259381/) | 2007 | Preclinical | Diabetes | Topical nepafenac inhibited early diabetic retinal disease in rats |
| [12506103](https://pubmed.ncbi.nlm.nih.gov/12506103/) | 2003 | Preclinical | Invest Ophthalmol Vis Sci | Topical nepafenac inhibited ocular neovascularisation in mouse models |
| [17964407](https://pubmed.ncbi.nlm.nih.gov/17964407/) | 2007 | Case report | J Cataract Refract Surg | Corneal melt associated with nepafenac after cataract surgery |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000818 | Nevanac | nepafenac | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-nepafenac-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Nevanac (EMA product number EMEA/H/C/000818), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> NEVANAC 1 mg/ml is indicated in adults for:
> - Prevention and treatment of postoperative pain and inflammation associated with cataract surgery
> - Reduction in the risk of postoperative macular oedema associated with cataract surgery in diabetic patients (see section 5.1)

Source: [Nevanac — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nevanac-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/000818; product information updated 23/01/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-nepafenac-1 -->

## Safety Considerations

- **Disease associations flagged by the knowledge graph** (from a drug-disease contraindication network, not from label text): rheumatoid arthritis, diabetes mellitus, diabetic ketoacidosis, blood coagulation disease, keratitis, keratoconjunctivitis, dry eye syndrome, xerophthalmia, and corneal ulcer. These should be checked against the SmPC, as the diabetes flag sits alongside an approved use in diabetic patients.
- **Corneal safety**: A published case report describes corneal melt with nepafenac after cataract surgery in a patient with graft-versus-host disease. This is consistent with the known risk of corneal healing problems with topical NSAIDs, and it matters for ocular surface disease.

Please refer to the SmPC for the full warnings, contraindications, and drug interactions.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 3 trials support nepafenac in postoperative ocular inflammation, pain, and macular oedema in diabetic patients. However, this evidence mainly covers the already approved use rather than a new indication. Evidence for broader retinal uses is small and exploratory. The other predicted indications lack evidence and should stay on Hold.

<!-- review:begin eu-lic-20261106-nepafenac-2 -->

> **Review correction (2026-11-24)**: Originally stated: "The EU authorization is cancelled, and evidence for broader retinal uses is small and exploratory." Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-nepafenac-2 -->

**To proceed, the following is needed:**
- Obtain and review the SmPC warnings and contraindications
- Obtain detailed mechanism-of-action data from DrugBank
- Review results from the trials in retinal surgery and diabetic macular oedema before pursuing those uses
- Define a corneal safety monitoring plan, especially for patients with ocular surface disease, diabetes, or rheumatoid arthritis

<!-- review:begin eu-lic-20261031-nepafenac-1 -->

> **Review correction (2026-11-24)**: Originally stated: "**To proceed, the following is needed:** / Confirm current market availability in the EU, since the only registered authorization is cancelled" Removed: it said the EU marketing authorisations were cancelled, discontinued, or not current, which did not match the EMA data (the EMA medicines data as of 2026-10-31). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261031-nepafenac-1 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "Confirm current market availability in the EU, since the only registered authorization is cancelled" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "The U authorization is cancelled, and e" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data were not available in the drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ilevro (nepafenac) prescribing information, Harrow Eye, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10f411d3-a81e-074a-e063-6294a90ab547) |
| 2026-12-01 | ", though the registered EU product is now cancelled." → EU authorisation status no longer hard-coded | Corrected | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Nevanac added as a quotation | Added a sourced section | [Nevanac — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/nevanac-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

