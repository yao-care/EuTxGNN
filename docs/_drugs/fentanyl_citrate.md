---
layout: default
title: Fentanyl Citrate
parent: AI Predictions (L5)
nav_order: 271
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
last_modified_at: 2026-12-22
description: "Fentanyl Citrate: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Effentora is indicated for the treatment of breakthrough pain (BTP) i…"
---

# Fentanyl Citrate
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

## Fentanyl Citrate: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fentanyl citrate is a potent opioid analgesic used for pain management.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**,
but the data compiled for this report contain **no clinical trials and no publications** supporting this direction, so it is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Effentora is indicated for the treatment of breakthrough pain (BTP) in adults with cancer who are already receiving maintenance opioid therapy for chronic cancer pain. BTP is a transitory exacerbation of pain that occurs on a background of otherwise controlled persistent pain. Patients receiving mai |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| EU Market Status | Marketed (valid licences: 3 of 5) |
| Number of Authorizations | 5 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fentanyl citrate: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), label version 2026-10-23; accessed 2026-12-22.) Fentanyl is generally known as a mu-opioid receptor agonist, but this could not be confirmed from curated drug annotations here.

Nephrogenic syndrome of inappropriate antidiuresis is caused by gain-of-function variants in the vasopressin V2 receptor (AVPR2) or, in some cases, GNAS. The defect lies at the level of the renal receptor, independent of vasopressin secretion. Opioids can modulate vasopressin release centrally, but this would not correct a receptor-level defect. A plausible mechanistic link is therefore not apparent, and the prediction is likely a computational artifact. Opioids have also been associated with SIADH-like effects in some reports, which would be a safety concern rather than a benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## EU Market Information

<!-- licenses:begin -->

| Authorization Number | Product Name | Active Substance | Status |
|------|------|------|------|
| EMEA/H/C/000833 | Effentora | fentanyl | Valid |
| EMEA/H/C/000959 | Instanyl | Fentanyl citrate | Valid |
| EMEA/H/C/001164 | PecFent | fentanyl | Valid |
| EMEA/H/C/000612 | Ionsys | fentanyl hydrochloride | Withdrawn |
| EMEA/H/C/002715 | Ionsys | fentanyl hydrochloride | Withdrawn |

<!-- licenses:end -->

## Safety Considerations

Please refer to the SmPC for safety information. Of note, opioids have been associated with SIADH-like effects in some reports, which is relevant to a condition involving impaired water excretion.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high TxGNN score, with no clinical trials or publications and no plausible mechanistic link, since the disease is driven by a renal V2 receptor defect rather than by opioid-sensitive pathways.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) from curated sources
- Warnings and contraindications from the SmPC
- Any preclinical or clinical evidence directly studying this disease
- Assessment of opioid-related effects on water balance

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-22 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

