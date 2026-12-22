---
layout: default
title: Anagrelide Hydrochloride
parent: AI Predictions (L5)
nav_order: 49
evidence_level: L5
indication_count: 2
drugbank_id: DB00261
monitor_inn: "Anagrelide"
predicted_indications: ["reactive thrombocytosis", "inverse Klippel-Trenaunay syndrome"]
last_modified_at: 2026-12-22
description: "Anagrelide Hydrochloride: predicted new indication Reactive thrombocytosis (evidence level L5). Approved use: Xagrid is indicated for the reduction of elevated platelet counts in…"
---

# Anagrelide Hydrochloride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Anagrelide Hydrochloride: Reactive thrombocytosis
{: .text-alpha }

## One-Sentence Summary

Anagrelide hydrochloride is a platelet-reducing agent used for myeloproliferative disorders such as essential thrombocythemia. The current Evidence Pack contains **no TxGNN-predicted indications**, **no original indication records**, and **no safety data**, making a standard drug repurposing evaluation impossible at this time. All critical data gaps must be resolved before an assessment can proceed.

---

## Quick Overview

| Item | Content |
|------|---------|
| Original Indication | Xagrid is indicated for the reduction of elevated platelet counts in at-risk essential-thrombocythaemia (ET) patients who are intolerant to their current therapy or whose elevated platelet counts are not reduced to an acceptable level by their current therapy. An at-risk patient An at-risk ET is def |
| EU Market Status | Marketed (valid licences: 2 of 2) |
| Predicted New Indication | Reactive thrombocytosis |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | — |
| Taiwan Market Status | Not marketed |
| Number of Authorizations | 2 (valid: 2) |
| Recommended Decision | **Hold** |

---

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000480 | Xagrid | anagrelide | Valid |
| EMEA/H/C/004585 | Anagrelide Viatris | anagrelide hydrochloride | Valid |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Evidence Pack for anagrelide hydrochloride is critically incomplete across all evaluation dimensions — there are no TxGNN repurposing predictions, no original indication data, and no safety profile available. Without these foundational inputs, no repurposing candidate evaluation can be conducted.

**To proceed, the following is needed:**

- **\[DG001 — Blocking\]** Obtain TFDA package insert warnings and contraindications (download and parse the SmPC PDF from the TFDA website) to enable safety pre-screening
- **\[DG002 — High\]** Retrieve mechanism of action (MOA) from DrugBank API to support mechanistic relevance analysis
- Run TxGNN prediction pipeline for anagrelide hydrochloride to generate candidate indications
- Confirm active ingredient name normalization — verify whether "anagrelide hydrochloride" maps correctly to a DrugBank node (query log shows 1 result returned, but no DrugBank ID was captured)
- Investigate Taiwan regulatory status through TFDA to confirm whether the drug is actively under review or has never been submitted
## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

