---
layout: default
title: Apixaban
parent: AI Predictions (L5)
nav_order: 56
evidence_level: L5
indication_count: 1
monitor_inn: "Apixaban"
predicted_indications: ["migraine disorder"]
last_modified_at: 2026-12-25
description: "Apixaban: predicted new indication migraine disorder (evidence level L5). Approved use: Treatment of venous thromboembolism (VTE) and prevention of recurrent…"
---

# Apixaban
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

## Apixaban: Factor Xa inhibitor → migraine disorder
{: .text-alpha }

## One-Sentence Summary

Apixaban is an oral anticoagulant that blocks coagulation factor Xa. The TxGNN model predicts it may be effective for **migraine disorder**, but the supporting evidence is thin: **1 clinical trial** (which does not study migraine directly) and **3 publications** (two case reports and one retrospective study) are linked to this prediction, and the case reports point in opposite directions.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Treatment of venous thromboembolism (VTE) and prevention of recurrent VTE in paediatric patients from 28 days to less than 18 years of age. AdultsPrevention of venous thromboembolic events (VTE) in adult patients who have undergone elective hip or knee replacement surgery. Prevention of stroke and s |
| Predicted New Indication | migraine disorder |
| TxGNN Prediction Score | 0.9902 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for apixaban: "Apixaban is a selective inhibitor of FXa. It does not require antithrombin III for antithrombotic activity. Apixaban inhibits free and clot-bound FXa, and prothrombinase activity. Apixaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25), label version 2026-09-24; accessed 2026-11-19.) Apixaban is known as a direct oral factor Xa inhibitor, which reduces thrombin generation and clot formation.

The link to migraine is indirect and speculative. Thromboembolic mechanisms, such as paradoxical embolism through a patent foramen ovale, and hypercoagulability associated with antiphospholipid antibodies have been proposed as contributors to migraine. Anticoagulation could therefore help in selected subgroups.

However, nothing shows that apixaban acts on core migraine pathophysiology such as CGRP signalling or cortical spreading depression. The published apixaban case reports contradict each other. The prediction should be treated as a hypothesis, not a supported use.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | Completed | 664 | Compares PFO closure, anticoagulants and antiplatelet therapy for preventing stroke recurrence. Migraine is not the primary condition or outcome, and apixaban is not specifically tested, so it gives no direct evidence for migraine. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33402037](https://pubmed.ncbi.nlm.nih.gov/33402037/) | 2021 | Retrospective study (75 patients) | Lupus | Antithrombotic therapy in refractory migraine with antiphospholipid antibodies; symptom improvement has been reported, but apixaban is not clearly the tested agent. |
| [28960288](https://pubmed.ncbi.nlm.nih.gov/28960288/) | 2017 | Case report | Headache | A 55-year-old woman had migraine with aura in remission for 12 years on warfarin. Symptoms returned within 3 weeks of switching to apixaban and resolved again after warfarin was resumed. |
| [37582651](https://pubmed.ncbi.nlm.nih.gov/37582651/) | 2023 | Case report | The Neurologist | Migraine with aura worsened after starting apixaban. The authors describe the literature on direct oral anticoagulants and migraine as scarce and controversial. |

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/002148 | Eliquis | apixaban | Valid |
| EMEA/H/C/005358 | Apixaban Accord | apixaban | Valid |

<!-- licenses:end -->

<!-- review:begin eu-lsmpc-20261225-apixaban-1 -->

## Authorised indications (EMA product information)

The text below is quoted verbatim from section 4.1 Therapeutic indications of the product information (summary of product characteristics) for Apixaban Accord (EMA product number EMEA/H/C/005358), as published by the European Medicines Agency (EPAR product information). It is the authorised indication of the medicine itself — not a prediction made on this page. Other products containing the same active substance may have a different authorised indication.

> Adults
> Prevention of venous thromboembolic events (VTE) in adult patients who have undergone elective hip or knee replacement surgery.

Source: [Apixaban Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/apixaban-accord-epar-product-information_en.pdf), section 4.1 Therapeutic indications; EMA product number EMEA/H/C/005358; product information updated 27/07/2026; accessed 2026-12-25.

<!-- review:end eu-lsmpc-20261225-apixaban-1 -->

## Safety Considerations

**Drug Interactions**: The interaction database lists 100 interacting drugs. Among those shown, the following are classed as **Major**:
- Acetylsalicylic acid
- Cobicistat
- Deferasirox
- Ibritumomab tiuxetan
- Tositumomab / Tositumomab (I-131)

Many other agents are classed as Moderate, including aprepitant, clarithromycin, clotrimazole, dexamethasone, fenfluramine, miconazole and rolapitant.

For warnings and contraindications, please refer to the SmPC. As an anticoagulant, apixaban carries a bleeding risk that matters especially when it is combined with antiplatelet drugs such as acetylsalicylic acid.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only linked trial does not study migraine, and the literature consists of two contradictory case reports and one retrospective study in which apixaban was not clearly the tested agent. No cited study directly shows benefit in migraine, so the evidence level is L5, and the high TxGNN score (0.9902) is not backed by clinical data. Bleeding risk also argues against use without stronger evidence.

**To proceed, the following is needed:**
- Mechanism of action data for apixaban and a plausible pathway to migraine
- A prospective controlled study in a defined subgroup, such as migraine with PFO or antiphospholipid antibodies
- Label warnings and contraindications from the SmPC, for a benefit-risk assessment in migraine patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against official European Medicines Agency data (centrally authorised medicines). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Eliquis (apixaban) prescribing information, Aphena Pharma Solutions - Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41a133ef-e461-48ad-8221-b735bdd0ec25) |
| 2026-12-25 | Section 4.1 Therapeutic indications of the EMA product information for Apixaban Accord added as a quotation | Added a sourced section | [Apixaban Accord — product information (EMA)](https://www.ema.europa.eu/en/documents/product-information/apixaban-accord-epar-product-information_en.pdf) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

