---
layout: default
title: Clopidogrel
parent: AI Predictions (L5)
nav_order: 154
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Clopidogrel: predicted new indication migraine with brainstem aura (evidence level L5). Approved use: Secondary prevention of atherothrombotic events (myocardial infarctio…"
monitor_inn: "Clopidogrel"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "rheumatoid arthritis"]
---

# Clopidogrel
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

## Clopidogrel: From Atherothrombotic Event Prevention to Migraine with Brainstem Aura
{: .text-alpha }

## One-Sentence Summary

Clopidogrel is an antiplatelet drug originally used to prevent atherothrombotic events after myocardial infarction, ischaemic stroke, peripheral arterial disease and acute coronary syndrome.
The TxGNN model predicts it may be effective for **migraine disorder**, the best-supported of its top predictions,
with **6 related clinical trials** and **20 publications** currently supporting this direction (the evidence is concentrated in patients with patent foramen ovale or after septal closure).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Secondary prevention of atherothrombotic events (myocardial infarction, ischaemic stroke, established peripheral arterial disease), acute coronary syndrome, and atrial fibrillation (with aspirin) |
| Predicted New Indication | Migraine disorder (rank 2 prediction; the rank 1 prediction, migraine with brainstem aura, has less evidence) |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 17 of 32) |
| Number of Authorizations | 32 (valid: 17) |
| Recommended Decision | Proceed with Guardrails |

**Note on prediction selection:** Of the top 10 predictions, migraine disorder (rank 2) has by far the strongest evidence, so this report focuses on it. Migraine with brainstem aura (rank 1) is closely related, but its evidence is limited to migraine with aura in general. The remaining predictions (osteoarthritis, tendinitis, myositis fibrosa, idiopathic granulomatous myositis, rheumatoid arthritis, osteoarthritis susceptibility, pseudoachondroplasia, fibromyalgia) have no supporting clinical evidence and should be placed on Hold.

---

## Why is This Prediction Reasonable?

Clopidogrel blocks the P2Y12 receptor on platelets and so reduces platelet aggregation. According to the Mechanism of Action section of the US FDA-approved prescribing information for clopidogrel: "Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets." ([DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227), label version 2025-05-30; accessed 2026-11-19.) This P2Y12 antiplatelet action is well established.

Platelet activation and paradoxical microemboli (small clots crossing from the venous to the arterial side, typically through a patent foramen ovale, PFO) may contribute to migraine, particularly migraine with aura. Platelet-derived vasoactive substances such as serotonin may also trigger cortical spreading depression. If so, blocking platelet aggregation could plausibly reduce attacks. Preclinical papers also link P2Y12 receptors to migraine models in mice.

The link between the original indication (preventing vascular and thrombotic events) and migraine is therefore the shared platelet/thrombotic pathway, rather than a similar disease. The caveat is that most supporting evidence comes from people with PFO or from patients after atrial septal defect closure. It is not yet clear that the benefit extends to migraine patients in general, and results across studies are heterogeneous.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) | Phase 2 | Completed | 1000 | COMPETE: compares anticoagulation vs antiplatelet vs migraine-specific medication in migraine with PFO. Most relevant trial |
| [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) | Phase 4 | Completed | 220 | CANOA: clopidogrel added to aspirin to prevent new-onset migraine after transcatheter ASD closure |
| [NCT02938182](https://clinicaltrials.gov/study/NCT02938182) | Phase 4 | Unknown | 50 | Clopidogrel to relieve migraine with right-to-left shunt; small, status uncertain, no results reported |
| [NCT04946734](https://clinicaltrials.gov/study/NCT04946734) | Phase 3 | Active, not recruiting | 440 | SPRING: PFO closure vs medicine for migraine; device-based, clopidogrel at most part of the comparator |
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | Completed | 664 | PFO closure vs anticoagulants vs antiplatelet therapy for stroke recurrence; migraine not the primary endpoint (indirect) |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | N/A | Terminated | 7 | Septal occluder device trial for migraine; terminated, not drug-specific, uninformative |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42526943](https://pubmed.ncbi.nlm.nih.gov/42526943/) | 2026 | RCT | BMJ | Multicentre, randomised, active-controlled, open-label trial of antithrombotic treatment for migraine prevention in patients with PFO |
| [26551304](https://pubmed.ncbi.nlm.nih.gov/26551304/) | 2015 | RCT | JAMA | CANOA: clopidogrel plus aspirin vs aspirin alone for migraine after transcatheter ASD closure |
| [32965476](https://pubmed.ncbi.nlm.nih.gov/32965476/) | 2021 | RCT | JAMA Cardiology | CANOA one-year results: benefit seen with 3 months of added clopidogrel; outcomes after stopping at 6 to 12 months were the question examined |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | RCT | Cephalalgia | Pilot randomised controlled study of clopidogrel as migraine prophylaxis |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | Systematic review | Headache | Reviews the role of antithrombotic drugs in migraine prevention |
| [40144614](https://pubmed.ncbi.nlm.nih.gov/40144614/) | 2025 | Systematic review | Indian J Thorac Cardiovasc Surg | Incidence and management of new-onset headache/migraine after transcatheter ASD closure |
| [38109984](https://pubmed.ncbi.nlm.nih.gov/38109984/) | 2024 | Study protocol | Am Heart J | Design and rationale of COMPETE (medication therapies for migraine with PFO) |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | Cohort | J Investig Med | Clopidogrel 75 mg/day added to existing prophylaxis in drug-refractory migraine with PFO |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | Cohort | Heart | Clopidogrel reduced migraine with aura after PFO/ASD closure |
| [30478066](https://pubmed.ncbi.nlm.nih.gov/30478066/) | 2018 | Retrospective review | Neurology | Off-label thienopyridine therapy in migraineurs with PFO |

---

## EU Market Information

The main ones are listed below (dosage forms are not recorded).

<!-- review:begin eu-lic-20261106-clopidogrel-1 -->

> **Review correction (2026-11-24)**: Originally stated: "All 12 centralised authorisations in the data compiled are valid. The main ones are listed below (dosage forms are not recorded)." Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-clopidogrel-1 -->

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000174 | Plavix | clopidogrel hydrogen sulfate | Valid |
| EMEA/H/C/000175 | Iscover | clopidogrel | Valid |
| EMEA/H/C/000975 | Clopidogrel Zentiva | clopidogrel | Valid |
| EMEA/H/C/001053 | Clopidogrel Teva (hydrogen sulphate) | clopidogrel (as hydrogen sulfate) | Valid |
| EMEA/H/C/001056 | Clopidogrel Krka | clopidogrel (as hydrochloride) | Valid |
| EMEA/H/C/001058 | Zyllt | clopidogrel (as hydrogen sulfate) | Valid |
| EMEA/H/C/001059 | Grepid | clopidogrel (as besilate) | Valid |
| EMEA/H/C/001134 | Clopidogrel Taw Pharma | clopidogrel hydrochloride | Valid |
| EMEA/H/C/001136 | Clopidogrel TAD | clopidogrel (as hydrochloride) | Valid |
| EMEA/H/C/001137 | Clopidogrel Krka d.d. | clopidogrel (as hydrochloride) | Valid |
| EMEA/H/C/001138 | Clopidogrel BGR | clopidogrel (as hydrogen sulfate) | Valid |
| EMEA/H/C/001189 | Clopidogrel Viatris | clopidogrel besilate | Valid |
| EMEA/H/C/002255 | Clopidogrel HCS | clopidogrel (as hydrochloride) | Valid |
| EMEA/H/C/004006 | Clopidogrel ratiopharm | clopidogrel (as hydrogen sulfate) | Valid |
| EMEA/H/C/001143 | DuoPlavin | clopidogrel; acetylsalicylic acid | Valid |
| EMEA/H/C/001144 | Clopidogrel/Acetylsalicylic acid Zentiva | clopidogrel; acetylsalicylic acid | Valid |
| EMEA/H/C/004996 | Clopidogrel / Acetylsalicylic acid Viatris | acetylsalicylic acid; clopidogrel hydrogen sulfate | Valid |
| EMEA/H/C/000974 | Clopidogrel BMS | clopidogrel (as hydrogen sulfate) | Withdrawn |
| EMEA/H/C/001054 | Clopidogrel 1A Pharma | clopidogrel | Withdrawn |
| EMEA/H/C/001132 | Clopidogrel DURA | clopidogrel (as hydrochloride) | Withdrawn |

Showing 20 of 32 EMA authorisations.

<!-- licenses:end -->

---

<!-- review:begin eu-lsmpc-20261225-clopidogrel-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Clopidogrel BGR (previously Zylagren) (EMA product number EMEA/H/C/001138), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Secondary prevention of atherothrombotic events
> Clopidogrel is indicated in:
> - Adult patients suffering from myocardial infarction (from a few days until less than 35 days), ischaemic stroke (from 7 days until less than 6 months) or established peripheral arterial disease.
> - Adult patients suffering from acute coronary syndrome:
> - Non-ST segment elevation acute coronary syndrome (unstable angina or non-Q-wave myocardial infarction), including patients undergoing a stent placement following percutaneous coronary intervention, in combination with acetylsalicylic acid (ASA).
> - ST segment elevation acute myocardial infarction, in combination with ASA in medically treated patients eligible for thrombolytic therapy.

Source: [Clopidogrel BGR (previously Zylagren) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/clopidogrel-bgr-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/001138; product information updated 11/03/2020; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-clopidogrel-1 -->

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text):** acute liver failure, hepatitis, blood coagulation disease, injury, thrombocytopenic purpura, active peptic ulcer disease, intracranial haemorrhage.
- **Drug Interactions (100 recorded; main ones):**
  - Major: omeprazole, esomeprazole, rabeprazole (proton pump inhibitors, which can reduce clopidogrel activation), pioglitazone, loperamide, repaglinide
  - Moderate: acetylsalicylic acid (bleeding risk when combined), bupropion, morphine, cimetidine, clarithromycin, lansoprazole, pantoprazole, among others
- **Bleeding risk** is a recognised concern and, together with the lack of confirmatory Phase 3 data, limits a stronger recommendation. Migraine patients are often otherwise healthy, so the benefit-risk balance needs particular care.

Please also refer to the SmPC for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several randomised studies (CANOA, a pilot RCT, and a recently published multicentre RCT) and a completed Phase 2 trial support a benefit of clopidogrel-based antiplatelet therapy in migraine, but mainly in people with PFO or after septal closure. Results are heterogeneous and there is no confirmatory Phase 3 evidence in the general migraine population, so progression should be limited to a research setting with bleeding-risk controls.

**To proceed, the following is needed:**
- Review the final results of COMPETE (NCT05546320) and the 2026 BMJ randomised trial before advancing
- Confirmatory Phase 3 evidence, ideally including migraine patients without PFO
- Detailed mechanism-of-action data (MOA)
- Bleeding-risk assessment and a patient-selection plan (for example, PFO or right-to-left shunt confirmed by imaging)
- A drug-interaction management plan, especially for proton pump inhibitors and aspirin
- Full review of the SmPC warnings and contraindications
- Clarification of the market situation

<!-- review:begin eu-lic-20261106-clopidogrel-2 -->

> **Review correction (2026-11-24)**: Originally stated: "Clarification of the market situation, since all 12 EU centralised authorisations in the data compiled are valid and the drug is marketed" Removed: the number or status of EU marketing authorisations stated here did not match the EMA data (the EMA medicines data as of 2026-11-06). The current number of EU marketing authorisations for this drug is shown in the Quick Overview and in the table under EU Market Information. Source: [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines).

<!-- review:end eu-lic-20261106-clopidogrel-2 -->

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "All 12 centralised authorisations in the data compiled are valid" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-24 | Removed: "since all 12 EU centralised authorisations in the data compiled are valid and the drug is marketed" | Corrected (revised 2026-11-24; earlier version kept in the record) | [EMA – Medicines (centrally authorised)](https://www.ema.europa.eu/en/medicines) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Clopidogrel BGR (previously Zylagren) added as a quotation | Added a sourced section | [Clopidogrel BGR (previously Zylagren) — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/clopidogrel-bgr-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

